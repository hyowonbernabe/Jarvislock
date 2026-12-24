import { atom, read, update } from 'claude-code'
import type { Child, EngineInterface, Register } from 'claude-code'

import type { Panel } from '../types'

// Links the open session to helper.py: its questions go in as prompts, finished answers go back to be spoken.
// Each line on the pipe is one JSON object.
const PANE = 'jarvislock'
const off: Panel = { status: 'Off. Type /jarvis to start.', facts: '' }
const panel = atom({ plugin: 'jarvislock', key: 'panel' } as const, off, { shape: 'panel-1' })

let child: Child | undefined
let isStarting = false
let facts = ''
let asked: string[] = []
const spoken = new Set<string>()

async function listen($: EngineInterface, args: string, online: boolean): Promise<void> {
  let isUp = false
  let buffer = ''
  let trouble = ''
  let token: Child
  try {
    const env = await $.process.hookEnv()
    const uv = ['uv', 'run', ...(online ? [] : ['--offline']), '--script', `${env.CLAUDE_PLUGIN_ROOT}/helper.py`]
    token = (await $.process.open({ argv: [...uv, ...args.split(' ').filter(Boolean)], env })).token
  } catch (error) {
    isStarting = false
    const status = `Could not start uv. See "The one key" in README.md. (${error instanceof Error ? error.message : String(error)})`
    await update($, panel, () => ({ status, facts: '' }))
    $.ui.toast(status)

    return
  }
  child = token
  isStarting = false
  for (;;) {
    const piece = await $.process.read({ token })
    if ('exit' in piece) break
    if (!('text' in piece)) continue
    if (piece.stream === 'stderr') {
      trouble = (trouble + piece.text).slice(-600)
      continue
    }
    buffer += piece.text
    const lines = buffer.split('\n')
    buffer = lines.pop() ?? ''
    for (const line of lines.filter(one => one.startsWith('{'))) {
      const said = JSON.parse(line) as { ask?: string; status?: string; facts?: string; error?: string }
      isUp = true
      if (said.facts !== undefined) facts = said.facts
      if (said.error !== undefined) {
        trouble = said.error
        $.ui.toast(said.error)
      }
      await update($, panel, was => ({ status: said.error ?? said.status ?? was.status, facts }))
      if (said.ask) {
        // The hook below does not run for this module's own prompts, so the facts go in here.
        const text = facts ? `${said.ask}\n\n${facts}` : said.ask
        asked = [...asked, text].slice(-20)
        void $.prompt.submit({ text, asUser: true })
      }
    }
  }
  if (child !== token) return
  child = undefined
  facts = ''
  if (!isUp && !online) {
    await update($, panel, () => ({ status: 'First start: downloading the speech model, about 600 MB.', facts: '' }))

    return listen($, args, true)
  }
  await update($, panel, () => ({ status: `Stopped. ${trouble.trim().split('\n').pop() ?? ''}`, facts: '' }))
}

async function toggle($: EngineInterface, args: string): Promise<string> {
  if (isStarting) return 'Jarvislock is already starting.'
  if (child !== undefined) {
    const token = child
    child = undefined
    await $.process.close({ token })
    facts = ''
    await update($, panel, () => off)

    return 'Jarvislock stopped.'
  }
  isStarting = true
  void listen($, args, false)
  void $.ui.open({ id: PANE, title: 'Jarvislock' })

  return 'Jarvislock is starting. The small status at the top right of the screen says when it is ready.'
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    await $.command.register({ name: 'jarvis', description: 'Start or stop the coach key: tap to talk, hold to type' })
    if (child === undefined) await update($, panel, () => off)

    return next(e)
  })

  on('command.run', { command: 'jarvis' }, async ($, e) => ({ text: await toggle($, e.args) }))

  on('prompt.submit', async ($, e, next) => {
    if (e.command || e.isMeta) return next(e)
    // Where the app sends the command as plain text, it still works.
    const typed = /^\s*\/jarvis\b(.*)$/i.exec(e.text)
    if (typed) return { drop: await toggle($, typed[1] ?? '') }

    return facts ? next({ ...e, context: [...(e.context ?? []), facts] }) : next(e)
  })

  // Only answers to questions from the key are spoken, not work typed into the session.
  on('turn.start', ($, e, next) => {
    if (e.agentId === undefined && asked.includes(e.text)) {
      asked.splice(asked.indexOf(e.text), 1)
      spoken.add(e.turnId)
    }

    return next(e)
  })

  on('turn.complete', async ($, e, next) => {
    const done = await next(e)
    if (child !== undefined && spoken.delete(e.turnId)) {
      const say = (e.reason === 'answer' && done.text) || 'Sorry, that did not work. Ask again.'
      await $.process.send({ token: child, text: JSON.stringify({ say }) + '\n' })
    }

    return done
  })

  on('ui.render', { component: 'Pane', requestId: PANE }, async ($, e) => {
    const { Box, Text } = $.ui.resolve(e)
    const now = await read($, panel)

    return (
      <Box flexDirection="column" gap={1}>
        <Text bold>{now.status}</Text>
        {now.facts === '' ? (
          <Text dimColor>No live match. The coach goes by what you tell it.</Text>
        ) : (
          now.facts.split('\n').map((line, i) => <Text key={String(i)} dimColor={i === 0}>{line}</Text>)
        )}
      </Box>
    )
  })
}

export type Panel = { status: string; facts: string }

declare module 'claude-code' {
  interface PluginState {
    jarvislock: { panel: Shaped<Panel> }
  }
}

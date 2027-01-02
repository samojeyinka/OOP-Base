import { lazy, Suspense, useEffect, useState } from 'react'
import { LoadingState } from '../../../components/common'

const MonacoEditor = lazy(() => import('@monaco-editor/react'))

type EditorTheme = 'vs-dark' | 'light'

function readEditorTheme(): EditorTheme {
  if (typeof document === 'undefined') {
    return 'vs-dark'
  }
  return document.documentElement.getAttribute('data-theme') === 'light' ? 'light' : 'vs-dark'
}

export interface PythonCodeEditorProps {
  value: string
  onChange: (value: string) => void
  readOnly?: boolean
  height?: string
}

export function PythonCodeEditor({
  value,
  onChange,
  readOnly = false,
  height = '440px',
}: PythonCodeEditorProps) {
  const [editorTheme, setEditorTheme] = useState<EditorTheme>(readEditorTheme)

  useEffect(() => {
    const observer = new MutationObserver(() => {
      setEditorTheme(readEditorTheme())
    })
    observer.observe(document.documentElement, {
      attributes: true,
      attributeFilter: ['data-theme'],
    })
    return () => observer.disconnect()
  }, [])

  return (
    <Suspense
      fallback={
        <LoadingState
          label="Loading Python editor..."
          className="h-[440px] rounded-none border-0"
        />
      }
    >
      <MonacoEditor
        height={height}
        defaultLanguage="python"
        language="python"
        theme={editorTheme}
        value={value}
        onChange={(nextValue) => onChange(nextValue ?? '')}
        loading={
          <LoadingState
            label="Initializing Monaco Editor..."
            className="h-[440px] rounded-none border-0"
          />
        }
        options={{
          readOnly,
          minimap: { enabled: false },
          fontSize: 14,
          lineHeight: 22,
          tabSize: 4,
          insertSpaces: true,
          detectIndentation: false,
          scrollBeyondLastLine: false,
          automaticLayout: true,
          wordWrap: 'off',
          padding: { top: 14, bottom: 14 },
          fontFamily:
            '"JetBrains Mono", "Cascadia Code", "Fira Code", ui-monospace, SFMono-Regular, Consolas, monospace',
          renderLineHighlight: 'line',
          cursorSmoothCaretAnimation: 'on',
          bracketPairColorization: { enabled: true },
        }}
      />
    </Suspense>
  )
}

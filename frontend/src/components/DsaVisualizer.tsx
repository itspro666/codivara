import { useMemo, useState } from 'react'
import { ChevronLeft, ChevronRight, RotateCcw, Play } from 'lucide-react'

type VisualData = Record<string, unknown>
type SortFrame = { values: number[]; active: number[]; label: string }
type TraceFrame = { title: string; detail: string; items?: string[]; values?: number[]; active?: number[] }

type Props = { kind?: string | null; data?: unknown }

function toData(value: unknown): VisualData {
  if (typeof value === 'string') {
    try {
      const parsed: unknown = JSON.parse(value)
      return parsed && typeof parsed === 'object' && !Array.isArray(parsed) ? parsed as VisualData : {}
    } catch { return {} }
  }
  return value && typeof value === 'object' && !Array.isArray(value) ? value as VisualData : {}
}

function numberArray(value: unknown, fallback: number[]) {
  return Array.isArray(value) ? value.map(Number).filter(Number.isFinite) : fallback
}

function stringBuckets(value: unknown): string[][] {
  if (!Array.isArray(value)) return []
  return value.map(bucket => Array.isArray(bucket) ? bucket.map(String) : [])
}

export default function DsaVisualizer({ kind, data }: Props) {
  const config = useMemo(() => toData(data), [data])
  const values = numberArray(config.values, [8, 3, 11, 5, 2])
  const textValue = typeof config.value === 'string' ? config.value : 'CODIVARA'
  const windowSize = Math.max(1, Math.min(values.length, Number(config.windowSize) || 3))
  const buckets = stringBuckets(config.buckets)
  const traceFrames = useMemo(() => {
    if (kind !== 'STEP_TRACE' || !Array.isArray(config.frames)) return [] as TraceFrame[]
    return config.frames.filter((frame): frame is TraceFrame => Boolean(frame && typeof frame === 'object' && !Array.isArray(frame) && typeof (frame as TraceFrame).title === 'string' && typeof (frame as TraceFrame).detail === 'string'))
  }, [config.frames, kind])
  const [step, setStep] = useState(0)

  const frames = useMemo(() => {
    if (kind !== 'BUBBLE_SORT') return [] as SortFrame[]
    const current = [...values]
    const result: SortFrame[] = [{ values: [...current], active: [], label: 'Start with the unsorted sequence.' }]
    for (let end = current.length - 1; end > 0; end--) {
      for (let index = 0; index < end; index++) {
        result.push({ values: [...current], active: [index, index + 1], label: `Compare ${current[index]} and ${current[index + 1]}.` })
        if (current[index] > current[index + 1]) {
          ;[current[index], current[index + 1]] = [current[index + 1], current[index]]
          result.push({ values: [...current], active: [index, index + 1], label: 'Swap because the left value is larger.' })
        }
      }
    }
    result.push({ values: [...current], active: [], label: 'The sequence is now in ascending order.' })
    return result
  }, [kind, values])

  const maxStep = kind === 'BUBBLE_SORT' ? Math.max(0, frames.length - 1)
    : kind === 'BINARY_SEARCH' ? Math.max(0, Math.ceil(Math.log2(values.length + 1)) + 1)
    : kind === 'STRING_SCAN' ? Math.floor((textValue.length - 1) / 2)
    : kind === 'TWO_POINTERS' ? Math.floor((values.length - 1) / 2)
    : kind === 'SLIDING_WINDOW' ? Math.max(0, values.length - windowSize)
    : kind === 'LINKED_LIST' ? Math.max(0, values.length - 1)
    : kind === 'STACK' || kind === 'QUEUE' ? 2
    : kind === 'HASH_TABLE' ? Math.max(0, buckets.length - 1)
    : kind === 'RECURSION_TREE' ? (Array.isArray(config.children) ? config.children.length + 1 : 1)
    : kind === 'STEP_TRACE' ? Math.max(0, traceFrames.length - 1)
    : Math.max(0, values.length - 1)

  const activeFrame = frames[Math.min(step, frames.length - 1)]
  const shownValues = kind === 'BUBBLE_SORT' && activeFrame ? activeFrame.values : values
  const activeIndices = kind === 'BUBBLE_SORT' && activeFrame ? activeFrame.active : []

  const binaryState = useMemo(() => {
    let low = 0
    let high = values.length - 1
    const target = Number(config.target ?? 16)
    let mid = -1
    for (let i = 0; i < step && low <= high; i++) {
      mid = Math.floor(low + (high - low) / 2)
      if (values[mid] === target) break
      if (values[mid] < target) low = mid + 1
      else high = mid - 1
    }
    if (low <= high) mid = Math.floor(low + (high - low) / 2)
    return { low, high, mid, target, found: low <= high && values[mid] === target }
  }, [config.target, step, values])

  const windowStart = Math.min(step, Math.max(0, values.length - windowSize))
  const windowSum = values.slice(windowStart, windowStart + windowSize).reduce((sum, value) => sum + value, 0)
  const stackValues = numberArray(config.values, [10, 20, 30])
  const stackState = step === 0 ? stackValues : step === 1 ? [...stackValues, Number(config.nextValue ?? 40)] : stackValues
  const queueValues = numberArray(config.values, [12, 18, 25])
  const queueWithEnqueue = [...queueValues, Number(config.nextValue ?? 31)]
  const queueState = step === 0 ? queueValues : step === 1 ? queueWithEnqueue : queueWithEnqueue.slice(1)

  const moveStep = (next: number) => setStep(Math.max(0, Math.min(maxStep, next)))
  const reset = () => setStep(0)
  const label = kind === 'STEP_TRACE' ? (traceFrames[Math.min(step, Math.max(0, traceFrames.length - 1))]?.detail || 'No trace steps are available for this draft.')
    : kind === 'ARRAY_TRAVERSAL' ? `Inspect index ${step}. The current value is ${values[Math.min(step, values.length - 1)]}.`
    : kind === 'BINARY_SEARCH' ? (binaryState.found ? `Target ${binaryState.target} found at index ${binaryState.mid}.` : `Search interval: indexes ${binaryState.low} through ${binaryState.high}.`)
    : kind === 'TWO_POINTERS' ? `Left index ${step}; right index ${values.length - 1 - step}. Compare the pair and move an endpoint.`
    : kind === 'STRING_SCAN' ? `Compare characters at positions ${step} and ${textValue.length - 1 - step}. Move both pointers inward.`
    : kind === 'SLIDING_WINDOW' ? `Window indexes ${windowStart} through ${windowStart + windowSize - 1}; current window sum is ${windowSum}.`
    : kind === 'BUBBLE_SORT' ? activeFrame?.label || 'Sorting trace.'
    : kind === 'LINKED_LIST' ? `Follow the next reference from node ${step + 1}. Each step advances to the next node.`
    : kind === 'STACK' ? step === 0 ? 'A stack starts empty of new operations; the existing top is the last inserted value.' : step === 1 ? `Push ${config.nextValue ?? 40} onto the top of the stack.` : 'Pop removes the current top element; the next item becomes the top.'
    : kind === 'QUEUE' ? step === 0 ? 'The queue serves the element at the front first.' : step === 1 ? `Enqueue ${config.nextValue ?? 31} at the rear.` : 'Dequeue removes the front element; the next item moves to the front.'
    : kind === 'HASH_TABLE' ? `Inspect bucket ${step}. Colliding keys can share a bucket; lookup compares keys within it.`
    : kind === 'RECURSION_TREE' ? step === 0 ? 'Start with the original call. Each recursive call reduces the remaining input.' : step > (Array.isArray(config.children) ? config.children.length : 0) ? 'The base case stops further recursive calls.' : `Expand recursive call ${step} and inspect its smaller subproblem.`
    : `Step ${step + 1} of ${maxStep + 1}.`

  const showNumericArray = !['COMPLEXITY_GROWTH', 'RECURSION_TREE', 'STRING_SCAN', 'LINKED_LIST', 'STACK', 'QUEUE', 'HASH_TABLE', 'STEP_TRACE'].includes(kind || '')

  return <section className="dsa-visualizer panel-card" aria-label="Interactive algorithm visualization">
    <div className="dsa-visualizer-head"><div><span className="section-eyebrow">INTERACTIVE TRACE</span><h3>{kind?.replaceAll('_', ' ').toLowerCase().replace(/\b\w/g, char => char.toUpperCase()) || 'Algorithm steps'}</h3></div><span className="dsa-live-pill"><span/> Step-by-step</span></div>
    {kind === 'STEP_TRACE' ? <StepTrace frame={traceFrames[Math.min(step, Math.max(0, traceFrames.length - 1))]} />
      : kind === 'COMPLEXITY_GROWTH' ? <ComplexityChart data={config} />
      : kind === 'RECURSION_TREE' ? <RecursionTrace data={config} step={step} />
      : kind === 'STRING_SCAN' ? <StringTrace value={textValue} step={step} />
      : kind === 'LINKED_LIST' ? <LinkedListTrace values={values} step={step} />
      : kind === 'STACK' ? <StackTrace values={stackState} />
      : kind === 'QUEUE' ? <QueueTrace values={queueState} />
      : kind === 'HASH_TABLE' ? <HashTableTrace buckets={buckets} active={step} />
      : <>
        {showNumericArray && <div className="dsa-array-stage">
          {shownValues.map((value, index) => {
            const active = activeIndices.includes(index) || (kind === 'ARRAY_TRAVERSAL' && index === step) || (kind === 'BINARY_SEARCH' && index === binaryState.mid) || (kind === 'TWO_POINTERS' && (index === step || index === values.length - 1 - step)) || (kind === 'SLIDING_WINDOW' && index >= windowStart && index < windowStart + windowSize)
            const eliminated = kind === 'BINARY_SEARCH' && (index < binaryState.low || index > binaryState.high)
            return <div className={`dsa-array-cell ${active ? 'active' : ''} ${eliminated ? 'eliminated' : ''}`} key={`${index}-${value}`}><b>{value}</b><small>{index}</small></div>
          })}
        </div>}
        {kind === 'BINARY_SEARCH' && <div className="dsa-pointer-legend"><span>Target: <b>{binaryState.target}</b></span><span>Low: <b>{binaryState.low}</b></span><span>Mid: <b>{binaryState.mid}</b></span><span>High: <b>{binaryState.high}</b></span></div>}
      </>}
    <div className="dsa-visualizer-caption" aria-live="polite">{label}</div>
    <div className="dsa-visualizer-controls"><button type="button" className="button button-secondary" onClick={reset}><RotateCcw size={14}/> Reset</button><div className="dsa-step-controls"><button type="button" className="icon-button" aria-label="Previous step" disabled={step === 0} onClick={() => moveStep(step - 1)}><ChevronLeft size={18}/></button><span>Step {Math.min(step + 1, maxStep + 1)} / {maxStep + 1}</span><button type="button" className="icon-button" aria-label="Next step" disabled={step >= maxStep} onClick={() => moveStep(step + 1)}><ChevronRight size={18}/></button></div><button type="button" className="button button-primary" disabled={step >= maxStep} onClick={() => moveStep(step + 1)}><Play size={13}/> Next step</button></div>
  </section>
}

function StepTrace({ frame }: { frame?: TraceFrame }) {
  if (!frame) return <div className="dsa-step-trace dsa-step-trace-empty">This draft does not yet contain visual trace frames.</div>
  const values = numberArray(frame.values, [])
  const active = Array.isArray(frame.active) ? frame.active : []
  const items = Array.isArray(frame.items) ? frame.items.map(String) : []
  return <div className="dsa-step-trace">
    <div className="dsa-step-trace-heading"><span>TRACE {String(frame.title).toUpperCase()}</span><p>{frame.detail}</p></div>
    {values.length > 0 && <div className="dsa-array-stage dsa-step-trace-values">{values.map((value, index) => <div className={`dsa-array-cell ${active.includes(index) ? 'active' : ''}`} key={`${index}-${value}`}><b>{value}</b><small>{index}</small></div>)}</div>}
    {items.length > 0 && <div className="dsa-step-trace-items">{items.map((item, index) => <div className="dsa-step-trace-item" key={`${index}-${item}`}><span>{index + 1}</span><code>{item}</code></div>)}</div>}
  </div>
}

function StringTrace({ value, step }: { value: string; step: number }) {
  return <div className="dsa-string-stage">{Array.from(value).map((char, index) => <span className={index === step || index === value.length - 1 - step ? 'active' : ''} key={`${char}-${index}`}>{char}</span>)}</div>
}

function LinkedListTrace({ values, step }: { values: number[]; step: number }) {
  return <div className="dsa-linked-list-stage">{values.map((value, index) => <div className="dsa-linked-node-wrap" key={`${index}-${value}`}><div className={`dsa-linked-node ${index === step ? 'active' : ''}`}><b>{value}</b><small>node {index + 1}</small></div>{index < values.length - 1 && <span className="dsa-linked-arrow" aria-hidden="true">→</span>}</div>)}<span className="dsa-linked-null">NULL</span></div>
}

function StackTrace({ values }: { values: number[] }) {
  return <div className="dsa-stack-stage"><div className="dsa-stack-items">{values.slice().reverse().map((value, index) => <div className={`dsa-stack-item ${index === 0 ? 'top' : ''}`} key={`${index}-${value}`}>{value}</div>)}</div><div className="dsa-stack-base">STACK · TOP</div></div>
}

function QueueTrace({ values }: { values: number[] }) {
  return <div className="dsa-queue-stage"><div className="dsa-queue-labels"><span>FRONT</span><span>REAR</span></div><div className="dsa-queue-items">{values.map((value, index) => <div className="dsa-queue-item" key={`${index}-${value}`}>{value}</div>)}</div><div className="dsa-queue-direction">DEQUEUE ← <span>FIFO</span> → ENQUEUE</div></div>
}

function HashTableTrace({ buckets, active }: { buckets: string[][]; active: number }) {
  return <div className="dsa-hash-stage">{buckets.map((bucket, index) => <div className={`dsa-hash-bucket ${active === index ? 'active' : ''}`} key={index}><b>{index}</b><div>{bucket.length ? bucket.map((value, itemIndex) => <span key={`${value}-${itemIndex}`}>{value}</span>) : <small>empty</small>}</div></div>)}</div>
}

function ComplexityChart({ data }: { data: VisualData }) {
  const sizes = numberArray(data.inputSizes, [1, 2, 4, 8, 16])
  const series = Array.isArray(data.series) ? data.series as { label: string; values: number[] }[] : []
  const max = Math.max(1, ...series.flatMap(item => item.values.map(Number)))
  return <div className="dsa-complexity-chart"><div className="dsa-chart-legend">{series.map(item => <span key={item.label}><i/>{item.label}</span>)}</div><div className="dsa-chart-bars">{sizes.map((size, index) => <div className="dsa-chart-column" key={size}><div className="dsa-chart-stack">{series.map(item => <span title={`${item.label}: ${item.values[index] ?? 0}`} style={{ height: `${Math.max(3, ((Number(item.values[index] ?? 0)) / max) * 100)}%` }} key={item.label}/>)}</div><small>{size}</small></div>)}</div><p>Illustrative relative operation counts, not measured wall-clock performance.</p></div>
}

function RecursionTrace({ data, step }: { data: VisualData; step: number }) {
  const children = Array.isArray(data.children) ? data.children.map(String) : []
  const visibleChildren = children.slice(0, Math.max(0, step))
  const showBase = step > children.length
  return <div className="dsa-recursion-trace"><div className="dsa-recursion-root">{String(data.root || 'Recursive call')}</div><div className="dsa-recursion-branches">{visibleChildren.map((child, index) => <div key={child}><span>{child}</span>{index < visibleChildren.length - 1 && <small>smaller subproblem</small>}</div>)}</div>{showBase && <div className="dsa-recursion-base">Base case · {String(data.baseCase || 'Stop when the input is empty.')}</div>}</div>
}

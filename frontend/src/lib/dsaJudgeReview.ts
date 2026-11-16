export type DsaJudgeCaseDraft = Readonly<{
  title: string
  stdin: string
  expectedStdout: string
  hidden: boolean
  sortOrder: number
}>

/** True when an administrator's editor differs from the persisted testcase. */
export function hasUnsavedTestCaseChanges(
  persisted: DsaJudgeCaseDraft,
  draft: DsaJudgeCaseDraft,
): boolean {
  return persisted.title !== draft.title ||
    persisted.stdin !== draft.stdin ||
    persisted.expectedStdout !== draft.expectedStdout ||
    persisted.hidden !== draft.hidden ||
    persisted.sortOrder !== draft.sortOrder
}

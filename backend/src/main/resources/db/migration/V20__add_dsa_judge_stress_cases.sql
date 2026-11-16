-- V20 adds a second independent hidden stress/regression case for each executable DSA candidate.
-- Every testcase stays DRAFT and requires administrator review; this migration never approves or publishes data.
-- Together with one public sample and one hidden boundary case, each candidate has a draft set of at least three.
-- The inserts are idempotent, require the exercise and judge config to remain DRAFT, and enforce the 50-case cap.

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094206172726179732d31 USING utf8mb4),
  CONVERT(0x360a2d313020302032313437343833363437202d32313437343833363438203720370a USING utf8mb4),
  CONVERT(0x323134373438333634370a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6172726179732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094206172726179732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094206172726179732d32 USING utf8mb4),
  CONVERT(0x380a3120312031203220322034203420340a USING utf8mb4),
  CONVERT(0x330a31203220340a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6172726179732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094206172726179732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094206261636b747261636b696e672d31 USING utf8mb4),
  CONVERT(0x340a322031203220310a USING utf8mb4),
  CONVERT(0x2d0a310a3120310a31203120320a312031203220320a3120320a31203220320a320a3220320a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6261636b747261636b696e672d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094206261636b747261636b696e672d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094206261636b747261636b696e672d32 USING utf8mb4),
  CONVERT(0x350a USING utf8mb4),
  CONVERT(0x31300a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6261636b747261636b696e672d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094206261636b747261636b696e672d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942062696e6172792d7365617263682d31 USING utf8mb4),
  CONVERT(0x3720320a312032203220322033203420350a USING utf8mb4),
  CONVERT(0x310a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x62696e6172792d7365617263682d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942062696e6172792d7365617263682d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942062696e6172792d7365617263682d32 USING utf8mb4),
  CONVERT(0x3720360a362037203120322033203420350a USING utf8mb4),
  CONVERT(0x300a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x62696e6172792d7365617263682d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942062696e6172792d7365617263682d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942062696e6172792d7365617263682d74726565732d31 USING utf8mb4),
  CONVERT(0x370a382034203132203220362031302031340a USING utf8mb4),
  CONVERT(0x56414c49440a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x62696e6172792d7365617263682d74726565732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942062696e6172792d7365617263682d74726565732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942062696e6172792d7365617263682d74726565732d32 USING utf8mb4),
  CONVERT(0x3620340a313520313020323020382031322031370a USING utf8mb4),
  CONVERT(0x31350a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x62696e6172792d7365617263682d74726565732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942062696e6172792d7365617263682d74726565732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942062696e6172792d74726565732d31 USING utf8mb4),
  CONVERT(0x370a312032203320342035203620370a USING utf8mb4),
  CONVERT(0x330a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x62696e6172792d74726565732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942062696e6172792d74726565732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942062696e6172792d74726565732d32 USING utf8mb4),
  CONVERT(0x370a312032203320342035203620370a USING utf8mb4),
  CONVERT(0x42414c414e4345440a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x62696e6172792d74726565732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942062696e6172792d74726565732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094206269742d6d616e6970756c6174696f6e2d31 USING utf8mb4),
  CONVERT(0x360a302031203720382032353520323134373438333634370a USING utf8mb4),
  CONVERT(0x300a310a330a310a380a33310a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6269742d6d616e6970756c6174696f6e2d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094206269742d6d616e6970756c6174696f6e2d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094206269742d6d616e6970756c6174696f6e2d32 USING utf8mb4),
  CONVERT(0x350a392034203920342031320a USING utf8mb4),
  CONVERT(0x31320a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6269742d6d616e6970756c6174696f6e2d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094206269742d6d616e6970756c6174696f6e2d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420627265616474682d66697273742d7365617263682d31 USING utf8mb4),
  CONVERT(0x3620350a3020310a3120320a3320340a3420350a3220300a350a USING utf8mb4),
  CONVERT(0x2d31202d31202d312032203120300a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x627265616474682d66697273742d7365617263682d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420627265616474682d66697273742d7365617263682d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420627265616474682d66697273742d7365617263682d32 USING utf8mb4),
  CONVERT(0x3620302030203520350a USING utf8mb4),
  CONVERT(0x340a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x627265616474682d66697273742d7365617263682d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420627265616474682d66697273742d7365617263682d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420636f756e74696e672d72616469782d736f72742d31 USING utf8mb4),
  CONVERT(0x3820350a3520302033203320312035203020320a USING utf8mb4),
  CONVERT(0x3020302031203220332033203520350a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x636f756e74696e672d72616469782d736f72742d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420636f756e74696e672d72616469782d736f72742d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420636f756e74696e672d72616469782d736f72742d32 USING utf8mb4),
  CONVERT(0x370a313030303030302030203939393939392031203130303030303020343220300a USING utf8mb4),
  CONVERT(0x302030203120343220393939393939203130303030303020313030303030300a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x636f756e74696e672d72616469782d736f72742d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420636f756e74696e672d72616469782d736f72742d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942064657074682d66697273742d7365617263682d31 USING utf8mb4),
  CONVERT(0x3720350a3020310a3120320a3320340a3420350a3520330a USING utf8mb4),
  CONVERT(0x330a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x64657074682d66697273742d7365617263682d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942064657074682d66697273742d7365617263682d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942064657074682d66697273742d7365617263682d32 USING utf8mb4),
  CONVERT(0x3520350a3020310a3120320a3220330a3320310a3320340a USING utf8mb4),
  CONVERT(0x4359434c450a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x64657074682d66697273742d7365617263682d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942064657074682d66697273742d7365617263682d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942064796e616d69632d70726f6772616d6d696e672d31 USING utf8mb4),
  CONVERT(0x342031330a312034203620390a USING utf8mb4),
  CONVERT(0x320a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x64796e616d69632d70726f6772616d6d696e672d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942064796e616d69632d70726f6772616d6d696e672d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942064796e616d69632d70726f6772616d6d696e672d32 USING utf8mb4),
  CONVERT(0x414243424441420a4244434142410a USING utf8mb4),
  CONVERT(0x340a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x64796e616d69632d70726f6772616d6d696e672d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942064796e616d69632d70726f6772616d6d696e672d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094206672657175656e63792d636f756e74696e672d31 USING utf8mb4),
  CONVERT(0x6161626263646465650a USING utf8mb4),
  CONVERT(0x340a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6672657175656e63792d636f756e74696e672d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094206672657175656e63792d636f756e74696e672d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094206672657175656e63792d636f756e74696e672d32 USING utf8mb4),
  CONVERT(0x313020340a352035203220322032203920392031203120310a USING utf8mb4),
  CONVERT(0x312032203520390a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6672657175656e63792d636f756e74696e672d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094206672657175656e63792d636f756e74696e672d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942067726170682d726570726573656e746174696f6e732d31 USING utf8mb4),
  CONVERT(0x3520360a3020340a3020310a3120330a3320340a3220310a3020310a USING utf8mb4),
  CONVERT(0x303a2031203120340a313a20330a323a20310a333a20340a343a202d0a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x67726170682d726570726573656e746174696f6e732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942067726170682d726570726573656e746174696f6e732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942067726170682d726570726573656e746174696f6e732d32 USING utf8mb4),
  CONVERT(0x3420360a USING utf8mb4),
  CONVERT(0x31320a31360a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x67726170682d726570726573656e746174696f6e732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942067726170682d726570726573656e746174696f6e732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094206772656564792d31 USING utf8mb4),
  CONVERT(0x360a3120340a3220330a3320350a3020320a3520370a3620380a USING utf8mb4),
  CONVERT(0x340a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6772656564792d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094206772656564792d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094206772656564792d32 USING utf8mb4),
  CONVERT(0x340a393030203934302039353020313130300a3931302031323030203131323020313133300a USING utf8mb4),
  CONVERT(0x330a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6772656564792d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094206772656564792d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420686173682d7461626c65732d31 USING utf8mb4),
  CONVERT(0x362031300a342036203120322032302033300a USING utf8mb4),
  CONVERT(0x3020310a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x686173682d7461626c65732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420686173682d7461626c65732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420686173682d7461626c65732d32 USING utf8mb4),
  CONVERT(0x370a6c697374656e0a73696c656e740a656e6c6973740a7261740a7461720a6172740a656c626f770a USING utf8mb4),
  CONVERT(0x6c697374656e2073696c656e7420656e6c6973740a72617420746172206172740a656c626f770a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x686173682d7461626c65732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420686173682d7461626c65732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942068656170732d616e642d7072696f726974792d7175657565732d31 USING utf8mb4),
  CONVERT(0x3820340a3520312039203220382033203720340a USING utf8mb4),
  CONVERT(0x392038203720350a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x68656170732d616e642d7072696f726974792d7175657565732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942068656170732d616e642d7072696f726974792d7175657565732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942068656170732d616e642d7072696f726974792d7175657565732d32 USING utf8mb4),
  CONVERT(0x330a3420312032203520390a33203320372031310a32202d3420300a USING utf8mb4),
  CONVERT(0x2d3420302031203220332035203720392031310a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x68656170732d616e642d7072696f726974792d7175657565732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942068656170732d616e642d7072696f726974792d7175657565732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094206c696e6561722d7365617263682d31 USING utf8mb4),
  CONVERT(0x3820350a3520312035203220352033203420350a USING utf8mb4),
  CONVERT(0x3020370a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6c696e6561722d7365617263682d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094206c696e6561722d7365617263682d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094206c696e6561722d7365617263682d32 USING utf8mb4),
  CONVERT(0x350a2d382030203137202d3320350a USING utf8mb4),
  CONVERT(0x2d382031370a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6c696e6561722d7365617263682d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094206c696e6561722d7365617263682d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094206c696e6b65642d6c697374732d31 USING utf8mb4),
  CONVERT(0x360a31203220332034203520360a USING utf8mb4),
  CONVERT(0x36203520342033203220310a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6c696e6b65642d6c697374732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094206c696e6b65642d6c697374732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094206c696e6b65642d6c697374732d32 USING utf8mb4),
  CONVERT(0x35202d310a31302032302033302034302035300a USING utf8mb4),
  CONVERT(0x4e4f0a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6c696e6b65642d6c697374732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094206c696e6b65642d6c697374732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094206d657267652d736f72742d31 USING utf8mb4),
  CONVERT(0x360a32203420312033203520300a USING utf8mb4),
  CONVERT(0x380a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6d657267652d736f72742d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094206d657267652d736f72742d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094206d657267652d736f72742d32 USING utf8mb4),
  CONVERT(0x3420350a2d352030203820380a2d37202d35203120382031300a USING utf8mb4),
  CONVERT(0x2d37202d35202d35203020312038203820382031300a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6d657267652d736f72742d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094206d657267652d736f72742d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094206d696e696d756d2d7370616e6e696e672d74726565732d31 USING utf8mb4),
  CONVERT(0x3520360a30203120320a31203220330a32203320310a33203420340a3020342031300a30203220380a USING utf8mb4),
  CONVERT(0x31300a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6d696e696d756d2d7370616e6e696e672d74726565732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094206d696e696d756d2d7370616e6e696e672d74726565732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094206d696e696d756d2d7370616e6e696e672d74726565732d32 USING utf8mb4),
  CONVERT(0x3420340a30203120310a31203220330a32203320350a30203320370a USING utf8mb4),
  CONVERT(0x44495354494e43545f574549474854530a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6d696e696d756d2d7370616e6e696e672d74726565732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094206d696e696d756d2d7370616e6e696e672d74726565732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094206d6f6e6f746f6e69632d737461636b2d31 USING utf8mb4),
  CONVERT(0x370a37332037342037352037312036392037322037360a USING utf8mb4),
  CONVERT(0x312031203420322031203120300a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6d6f6e6f746f6e69632d737461636b2d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094206d6f6e6f746f6e69632d737461636b2d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094206d6f6e6f746f6e69632d737461636b2d32 USING utf8mb4),
  CONVERT(0x3720330a312033202d31202d332035203320360a USING utf8mb4),
  CONVERT(0x3320332035203520360a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6d6f6e6f746f6e69632d737461636b2d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094206d6f6e6f746f6e69632d737461636b2d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094207072656669782d73756d732d31 USING utf8mb4),
  CONVERT(0x3520330a32202d312033203020340a3020340a3120330a3220320a USING utf8mb4),
  CONVERT(0x380a320a330a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x7072656669782d73756d732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094207072656669782d73756d732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094207072656669782d73756d732d32 USING utf8mb4),
  CONVERT(0x3620330a31203220312032203120310a USING utf8mb4),
  CONVERT(0x340a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x7072656669782d73756d732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094207072656669782d73756d732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942070726f626c656d2d736f6c76696e672d7061747465726e732d31 USING utf8mb4),
  CONVERT(0x7077776b65770a USING utf8mb4),
  CONVERT(0x330a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x70726f626c656d2d736f6c76696e672d7061747465726e732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942070726f626c656d2d736f6c76696e672d7061747465726e732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942070726f626c656d2d736f6c76696e672d7061747465726e732d32 USING utf8mb4),
  CONVERT(0x362031300a31203220332034203620380a USING utf8mb4),
  CONVERT(0x5945530a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x70726f626c656d2d736f6c76696e672d7061747465726e732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942070726f626c656d2d736f6c76696e672d7061747465726e732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094207175657565732d616e642d6465717565732d31 USING utf8mb4),
  CONVERT(0x3220380a454e512031300a454e512032300a454e512033300a46524f4e540a4445510a46524f4e540a4445510a454d5054590a USING utf8mb4),
  CONVERT(0x4f4b0a4f4b0a46554c4c0a31300a31300a32300a32300a545255450a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x7175657565732d616e642d6465717565732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094207175657565732d616e642d6465717565732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e28094207175657565732d616e642d6465717565732d32 USING utf8mb4),
  CONVERT(0x61626361626362620a USING utf8mb4),
  CONVERT(0x6120612061206220632023202320230a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x7175657565732d616e642d6465717565732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e28094207175657565732d616e642d6465717565732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420717569636b736f72742d31 USING utf8mb4),
  CONVERT(0x360a37203220312036203820350a USING utf8mb4),
  CONVERT(0x32203120352036203820370a320a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x717569636b736f72742d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420717569636b736f72742d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420717569636b736f72742d32 USING utf8mb4),
  CONVERT(0x370a342031203420322034203320340a USING utf8mb4),
  CONVERT(0x312032203320342034203420340a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x717569636b736f72742d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420717569636b736f72742d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420726563757273696f6e2d31 USING utf8mb4),
  CONVERT(0x350a2d3220352037202d313020340a USING utf8mb4),
  CONVERT(0x340a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x726563757273696f6e2d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420726563757273696f6e2d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420726563757273696f6e2d32 USING utf8mb4),
  CONVERT(0x330a31203220330a USING utf8mb4),
  CONVERT(0x2d0a310a320a3120320a330a3120330a3220330a31203220330a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x726563757273696f6e2d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420726563757273696f6e2d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942073686f72746573742d70617468732d31 USING utf8mb4),
  CONVERT(0x3520360a30203120340a30203220310a32203120320a31203320310a32203320350a33203420330a300a USING utf8mb4),
  CONVERT(0x3020332031203420370a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x73686f72746573742d70617468732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942073686f72746573742d70617468732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942073686f72746573742d70617468732d32 USING utf8mb4),
  CONVERT(0x3420340a30203120340a312032202d320a32203120310a32203320350a300a USING utf8mb4),
  CONVERT(0x4e45474154495645204359434c450a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x73686f72746573742d70617468732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942073686f72746573742d70617468732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420736c6964696e672d77696e646f772d31 USING utf8mb4),
  CONVERT(0x3820330a2d352034202d322037202d3120332032202d360a USING utf8mb4),
  CONVERT(0x390a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x736c6964696e672d77696e646f772d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420736c6964696e672d77696e646f772d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420736c6964696e672d77696e646f772d32 USING utf8mb4),
  CONVERT(0x7077776b6577f09f9982700a USING utf8mb4),
  CONVERT(0x350a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x736c6964696e672d77696e646f772d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420736c6964696e672d77696e646f772d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420736f7274696e672d66756e64616d656e74616c732d31 USING utf8mb4),
  CONVERT(0x370a33202d3120332030202d31203920330a USING utf8mb4),
  CONVERT(0x2d31202d31203020332033203320390a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x736f7274696e672d66756e64616d656e74616c732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420736f7274696e672d66756e64616d656e74616c732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420736f7274696e672d66756e64616d656e74616c732d32 USING utf8mb4),
  CONVERT(0x350a383020416c6963650a393520426f620a383020436172610a39352044616e0a3730204576650a USING utf8mb4),
  CONVERT(0x45766520416c696365204361726120426f622044616e0a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x736f7274696e672d66756e64616d656e74616c732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420736f7274696e672d66756e64616d656e74616c732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420737461636b732d31 USING utf8mb4),
  CONVERT(0x7b5b28295d28297d0a USING utf8mb4),
  CONVERT(0x5945530a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x737461636b732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420737461636b732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420737461636b732d32 USING utf8mb4),
  CONVERT(0x360a32203120322034203320350a USING utf8mb4),
  CONVERT(0x342032203420352035202d310a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x737461636b732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420737461636b732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420737472696e67732d31 USING utf8mb4),
  CONVERT(0x41206d616e2c206120706c616e2c20612063616e616c3a2050616e616d61210a USING utf8mb4),
  CONVERT(0x5945530a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x737472696e67732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420737472696e67732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420737472696e67732d32 USING utf8mb4),
  CONVERT(0x6c6f76656c656574636f64650a USING utf8mb4),
  CONVERT(0x320a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x737472696e67732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420737472696e67732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420746f706f6c6f676963616c2d736f72742d31 USING utf8mb4),
  CONVERT(0x3620350a3520320a3520300a3420300a3420310a3220330a USING utf8mb4),
  CONVERT(0x504f535349424c450a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x746f706f6c6f676963616c2d736f72742d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420746f706f6c6f676963616c2d736f72742d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420746f706f6c6f676963616c2d736f72742d32 USING utf8mb4),
  CONVERT(0x3520350a3020310a3020320a3120330a3220330a3320340a USING utf8mb4),
  CONVERT(0x3020312032203320340a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x746f706f6c6f676963616c2d736f72742d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420746f706f6c6f676963616c2d736f72742d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420747265652d74726176657273616c732d31 USING utf8mb4),
  CONVERT(0x370a312032203320342035203620370a USING utf8mb4),
  CONVERT(0x312032203320342035203620370a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x747265652d74726176657273616c732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420747265652d74726176657273616c732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420747265652d74726176657273616c732d32 USING utf8mb4),
  CONVERT(0x370a312032203320342035203620370a USING utf8mb4),
  CONVERT(0x310a3320320a342035203620370a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x747265652d74726176657273616c732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420747265652d74726176657273616c732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942074726965732d31 USING utf8mb4),
  CONVERT(0x3520340a6170706c650a6170700a6170706c69636174696f6e0a6261740a626174680a6170700a61700a6261740a6361740a USING utf8mb4),
  CONVERT(0x5945530a5945530a5945530a4e4f0a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x74726965732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942074726965732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942074726965732d32 USING utf8mb4),
  CONVERT(0x370a534541524348206361740a494e53455254206361740a534541524348206361740a5052454649582063610a494e53455254206361720a505245464958206361720a534541524348206361720a USING utf8mb4),
  CONVERT(0x4e4f0a5945530a5945530a5945530a5945530a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x74726965732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942074726965732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942074776f2d706f696e746572732d31 USING utf8mb4),
  CONVERT(0x362031310a31203220332034203520360a USING utf8mb4),
  CONVERT(0x5945530a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x74776f2d706f696e746572732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942074776f2d706f696e746572732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e280942074776f2d706f696e746572732d32 USING utf8mb4),
  CONVERT(0x3820320a3220312032203320322034203220350a USING utf8mb4),
  CONVERT(0x340a312033203420350a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x74776f2d706f696e746572732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e280942074776f2d706f696e746572732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420756e696f6e2d66696e642d31 USING utf8mb4),
  CONVERT(0x3520370a53414d45203020340a554e494f4e203020310a554e494f4e203120320a53414d45203020320a554e494f4e203320340a53414d45203020340a53414d45203320340a USING utf8mb4),
  CONVERT(0x4e4f0a5945530a4e4f0a5945530a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x756e696f6e2d66696e642d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420756e696f6e2d66696e642d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x44726166742073747265737320e2809420756e696f6e2d66696e642d32 USING utf8mb4),
  CONVERT(0x3520350a3020310a3120320a3320340a3020320a3220330a USING utf8mb4),
  CONVERT(0x3020320a USING utf8mb4),
  TRUE,2,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x756e696f6e2d66696e642d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x44726166742073747265737320e2809420756e696f6e2d66696e642d32 USING utf8mb4));

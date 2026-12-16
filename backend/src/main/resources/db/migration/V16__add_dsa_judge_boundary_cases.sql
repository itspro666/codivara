-- V16 adds one independently authored boundary/edge candidate per executable DSA exercise.
-- All added cases remain hidden DRAFT data and require manual administrator review.
-- This migration also repairs two draft contract/sample inconsistencies without approving them.

UPDATE dsa_exercises
SET problem_statement=CONVERT(0x476976656e2061206d756c7469736574206f6620696e7465676572732c2070726f647563652065766572792064697374696e6374207375627365742065786163746c79206f6e63652e20536f72742076616c7565732077697468696e20656163682073756273657420616e64206f7264657220737562736574206c696e6573206c657869636f67726170686963616c6c792062792074686569722076616c75652073657175656e6365732e205072696e7420612073696e676c652068797068656e20282d2920666f722074686520656d707479207375627365742e0a0a496e70757420666f726d61743a206e20666f6c6c6f776564206279206e20696e7465676572732e0a4f757470757420666f726d61743a206f6e652063616e6f6e6963616c2073756273657420706572206c696e653b20272d2720726570726573656e74732074686520656d707479207375627365742e USING utf8mb4),
    sample_output_description=CONVERT(0x5072696e742065766572792064697374696e6374207375627365742065786163746c79206f6e63652c206f6e6520706572206c696e652e20536f72742076616c7565732077697468696e20656163682073756273657420616e64206f7264657220737562736574206c696e6573206c657869636f67726170686963616c6c792062792074686569722076616c75652073657175656e6365732e205072696e7420612073696e676c652068797068656e20282d2920666f722074686520656d707479207375627365742e USING utf8mb4),
    solution_markdown=CONVERT(0x536f7274207468652076616c75657320616e6420636f6d707265737320657175616c2076616c75657320696e746f2076616c75652f636f756e742070616972732e205265637572736976656c792063686f6f7365206120636f756e742066726f6d207a65726f207468726f7567682074686520617661696c61626c65206672657175656e637920666f7220656163682064697374696e63742076616c75652e2054686973207669736974732065766572792064697374696e6374206d756c746973657420737562736574206f6e63652e20456d6974207468652073656c65637465642076616c75657320696e20617363656e64696e67206f726465723b20656d697420272d2720666f722074686520656d707479207375627365742e20546865206f75747075742069732063616e6f6e6963616c20616e642064657465726d696e69737469632e2057697468206e203c3d2031322c206578706f6e656e7469616c206f75747075742069732065787065637465642e2054696d65206973204f28325e6e202a206e2920617320612073696d706c6520757070657220626f756e6420696e636c7564696e67206f757470757420636f6e737472756374696f6e3b20726563757273696f6e2f70617468207370616365206973204f286e292e USING utf8mb4)
WHERE slug=CONVERT(0x6261636b747261636b696e672d31 USING utf8mb4) AND status='DRAFT';

UPDATE dsa_exercise_judge_configs c
JOIN dsa_exercises e ON e.id=c.exercise_id
SET c.output_contract=CONVERT(0x5072696e742065766572792064697374696e6374207375627365742065786163746c79206f6e63652c206f6e6520706572206c696e652e20536f72742076616c7565732077697468696e20656163682073756273657420616e64206f7264657220737562736574206c696e6573206c657869636f67726170686963616c6c792062792074686569722076616c75652073657175656e6365732e205072696e7420612073696e676c652068797068656e20282d2920666f722074686520656d707479207375627365742e USING utf8mb4)
WHERE e.slug=CONVERT(0x6261636b747261636b696e672d31 USING utf8mb4) AND e.status='DRAFT' AND c.status='DRAFT';

UPDATE dsa_exercise_test_cases t
JOIN dsa_exercises e ON e.id=t.exercise_id
SET t.expected_stdout=CONVERT(0x2d0a310a3120320a31203220320a312032203220330a31203220330a3120330a320a3220320a32203220330a3220330a330a USING utf8mb4)
WHERE e.slug=CONVERT(0x6261636b747261636b696e672d31 USING utf8mb4) AND e.status='DRAFT'
  AND t.title=CONVERT(0x44726166742073616d706c6520e28094206261636b747261636b696e672d31 USING utf8mb4) AND t.status='DRAFT' AND t.is_hidden=FALSE;

UPDATE dsa_exercises
SET title=CONVERT(0x436865636b207468652064697374696e63742d656467652d77656967687420636f6e646974696f6e20666f72204d535420756e697175656e657373 USING utf8mb4),
    problem_statement=CONVERT(0x466f72206120636f6e6e656374656420756e64697265637465642067726170682c2064657465726d696e65207768657468657220657665727920656467652068617320612064697374696e6374207765696768742e2050616972776973652d64697374696e637420656467652077656967687473206172652073756666696369656e7420666f7220616e204d535420746f20626520756e697175652e205265706561746564207765696768747320646f206e6f742070726f7665207468617420746865204d5354206973206e6f6e2d756e697175653b2074686973206578657263697365207265706f727473206f6e6c792077686574686572207468652073756666696369656e7420636f6e646974696f6e20686f6c64732e5c6e5c6e496e7075743a206e206d20666f6c6c6f776564206279206d20756e64697265637465642077656967687465642065646765732075207620772e5c6e4f75747075743a2044495354494e43545f574549474854532069662065766572792065646765207765696768742069732070616972776973652064697374696e63742c206f74686572776973652052455045415445445f574549474854532e USING utf8mb4)
WHERE slug=CONVERT(0x6d696e696d756d2d7370616e6e696e672d74726565732d32 USING utf8mb4) AND status='DRAFT';

-- Additional DRAFT cases. Hidden data is never returned by learner-facing endpoints.
INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094206172726179732d31 USING utf8mb4),
  CONVERT(0x310a2d323134373438333634380a USING utf8mb4),
  CONVERT(0x2d323134373438333634380a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6172726179732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094206172726179732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094206172726179732d32 USING utf8mb4),
  CONVERT(0x300a0a USING utf8mb4),
  CONVERT(0x300a0a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6172726179732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094206172726179732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094206261636b747261636b696e672d31 USING utf8mb4),
  CONVERT(0x300a USING utf8mb4),
  CONVERT(0x2d0a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6261636b747261636b696e672d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094206261636b747261636b696e672d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094206261636b747261636b696e672d32 USING utf8mb4),
  CONVERT(0x320a USING utf8mb4),
  CONVERT(0x300a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6261636b747261636b696e672d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094206261636b747261636b696e672d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942062696e6172792d7365617263682d31 USING utf8mb4),
  CONVERT(0x3520390a3120322033203420350a USING utf8mb4),
  CONVERT(0x2d310a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x62696e6172792d7365617263682d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942062696e6172792d7365617263682d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942062696e6172792d7365617263682d32 USING utf8mb4),
  CONVERT(0x3520330a3120322033203420350a USING utf8mb4),
  CONVERT(0x320a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x62696e6172792d7365617263682d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942062696e6172792d7365617263682d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942062696e6172792d7365617263682d74726565732d31 USING utf8mb4),
  CONVERT(0x330a3130203520380a USING utf8mb4),
  CONVERT(0x494e56414c49440a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x62696e6172792d7365617263682d74726565732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942062696e6172792d7365617263682d74726565732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942062696e6172792d7365617263682d74726565732d32 USING utf8mb4),
  CONVERT(0x3320340a32203120330a USING utf8mb4),
  CONVERT(0x494e56414c49440a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x62696e6172792d7365617263682d74726565732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942062696e6172792d7365617263682d74726565732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942062696e6172792d74726565732d31 USING utf8mb4),
  CONVERT(0x340a312032202320330a USING utf8mb4),
  CONVERT(0x330a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x62696e6172792d74726565732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942062696e6172792d74726565732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942062696e6172792d74726565732d32 USING utf8mb4),
  CONVERT(0x350a3120322023203320230a USING utf8mb4),
  CONVERT(0x554e42414c414e4345440a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x62696e6172792d74726565732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942062696e6172792d74726565732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094206269742d6d616e6970756c6174696f6e2d31 USING utf8mb4),
  CONVERT(0x340a30203120323535203235360a USING utf8mb4),
  CONVERT(0x300a310a380a310a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6269742d6d616e6970756c6174696f6e2d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094206269742d6d616e6970756c6174696f6e2d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094206269742d6d616e6970756c6174696f6e2d32 USING utf8mb4),
  CONVERT(0x350a2d352037202d352037202d350a USING utf8mb4),
  CONVERT(0x2d350a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6269742d6d616e6970756c6174696f6e2d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094206269742d6d616e6970756c6174696f6e2d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420627265616474682d66697273742d7365617263682d31 USING utf8mb4),
  CONVERT(0x3420310a3020310a310a USING utf8mb4),
  CONVERT(0x312030202d31202d310a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x627265616474682d66697273742d7365617263682d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420627265616474682d66697273742d7365617263682d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420627265616474682d66697273742d7365617263682d32 USING utf8mb4),
  CONVERT(0x3220302030203120310a USING utf8mb4),
  CONVERT(0x2d310a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x627265616474682d66697273742d7365617263682d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420627265616474682d66697273742d7365617263682d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420636f756e74696e672d72616469782d736f72742d31 USING utf8mb4),
  CONVERT(0x3020300a0a USING utf8mb4),
  CONVERT(0x0a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x636f756e74696e672d72616469782d736f72742d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420636f756e74696e672d72616469782d736f72742d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420636f756e74696e672d72616469782d736f72742d32 USING utf8mb4),
  CONVERT(0x350a302031302031203130302031300a USING utf8mb4),
  CONVERT(0x302031203130203130203130300a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x636f756e74696e672d72616469782d736f72742d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420636f756e74696e672d72616469782d736f72742d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942064657074682d66697273742d7365617263682d31 USING utf8mb4),
  CONVERT(0x3520300a USING utf8mb4),
  CONVERT(0x350a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x64657074682d66697273742d7365617263682d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942064657074682d66697273742d7365617263682d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942064657074682d66697273742d7365617263682d32 USING utf8mb4),
  CONVERT(0x3320320a3020310a3120320a USING utf8mb4),
  CONVERT(0x414359434c49430a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x64657074682d66697273742d7365617263682d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942064657074682d66697273742d7365617263682d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942064796e616d69632d70726f6772616d6d696e672d31 USING utf8mb4),
  CONVERT(0x3220330a3220340a USING utf8mb4),
  CONVERT(0x2d310a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x64796e616d69632d70726f6772616d6d696e672d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942064796e616d69632d70726f6772616d6d696e672d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942064796e616d69632d70726f6772616d6d696e672d32 USING utf8mb4),
  CONVERT(0x6162630a78797a0a USING utf8mb4),
  CONVERT(0x300a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x64796e616d69632d70726f6772616d6d696e672d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942064796e616d69632d70726f6772616d6d696e672d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094206672657175656e63792d636f756e74696e672d31 USING utf8mb4),
  CONVERT(0x6161626263630a USING utf8mb4),
  CONVERT(0x2d310a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6672657175656e63792d636f756e74696e672d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094206672657175656e63792d636f756e74696e672d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094206672657175656e63792d636f756e74696e672d32 USING utf8mb4),
  CONVERT(0x3520320a3320312032203120320a USING utf8mb4),
  CONVERT(0x3120320a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6672657175656e63792d636f756e74696e672d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094206672657175656e63792d636f756e74696e672d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942067726170682d726570726573656e746174696f6e732d31 USING utf8mb4),
  CONVERT(0x3320300a USING utf8mb4),
  CONVERT(0x303a202d0a313a202d0a323a202d0a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x67726170682d726570726573656e746174696f6e732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942067726170682d726570726573656e746174696f6e732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942067726170682d726570726573656e746174696f6e732d32 USING utf8mb4),
  CONVERT(0x3020300a USING utf8mb4),
  CONVERT(0x300a300a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x67726170682d726570726573656e746174696f6e732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942067726170682d726570726573656e746174696f6e732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094206772656564792d31 USING utf8mb4),
  CONVERT(0x330a3120320a3220330a3320340a USING utf8mb4),
  CONVERT(0x330a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6772656564792d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094206772656564792d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094206772656564792d32 USING utf8mb4),
  CONVERT(0x300a0a0a USING utf8mb4),
  CONVERT(0x300a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6772656564792d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094206772656564792d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420686173682d7461626c65732d31 USING utf8mb4),
  CONVERT(0x3220300a2d3320330a USING utf8mb4),
  CONVERT(0x3020310a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x686173682d7461626c65732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420686173682d7461626c65732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420686173682d7461626c65732d32 USING utf8mb4),
  CONVERT(0x300a USING utf8mb4),
  CONVERT('' USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x686173682d7461626c65732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420686173682d7461626c65732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942068656170732d616e642d7072696f726974792d7175657565732d31 USING utf8mb4),
  CONVERT(0x3520330a2d35202d31202d31202d33202d320a USING utf8mb4),
  CONVERT(0x2d31202d31202d320a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x68656170732d616e642d7072696f726974792d7175657565732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942068656170732d616e642d7072696f726974792d7175657565732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942068656170732d616e642d7072696f726974792d7175657565732d32 USING utf8mb4),
  CONVERT(0x320a300a33202d32203020350a USING utf8mb4),
  CONVERT(0x2d32203020350a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x68656170732d616e642d7072696f726974792d7175657565732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942068656170732d616e642d7072696f726974792d7175657565732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094206c696e6561722d7365617263682d31 USING utf8mb4),
  CONVERT(0x3320350a31203220330a USING utf8mb4),
  CONVERT(0x2d31202d310a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6c696e6561722d7365617263682d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094206c696e6561722d7365617263682d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094206c696e6561722d7365617263682d32 USING utf8mb4),
  CONVERT(0x300a USING utf8mb4),
  CONVERT(0x454d5054590a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6c696e6561722d7365617263682d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094206c696e6561722d7365617263682d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094206c696e6b65642d6c697374732d31 USING utf8mb4),
  CONVERT(0x300a0a USING utf8mb4),
  CONVERT(0x0a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6c696e6b65642d6c697374732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094206c696e6b65642d6c697374732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094206c696e6b65642d6c697374732d32 USING utf8mb4),
  CONVERT(0x3120300a370a USING utf8mb4),
  CONVERT(0x5945530a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6c696e6b65642d6c697374732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094206c696e6b65642d6c697374732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094206d657267652d736f72742d31 USING utf8mb4),
  CONVERT(0x330a33203220310a USING utf8mb4),
  CONVERT(0x330a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6d657267652d736f72742d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094206d657267652d736f72742d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094206d657267652d736f72742d32 USING utf8mb4),
  CONVERT(0x3020330a0a2d33203020380a USING utf8mb4),
  CONVERT(0x2d33203020380a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6d657267652d736f72742d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094206d657267652d736f72742d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094206d696e696d756d2d7370616e6e696e672d74726565732d31 USING utf8mb4),
  CONVERT(0x3120300a USING utf8mb4),
  CONVERT(0x300a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6d696e696d756d2d7370616e6e696e672d74726565732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094206d696e696d756d2d7370616e6e696e672d74726565732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094206d696e696d756d2d7370616e6e696e672d74726565732d32 USING utf8mb4),
  CONVERT(0x3320330a30203120310a31203220320a30203220320a USING utf8mb4),
  CONVERT(0x52455045415445445f574549474854530a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6d696e696d756d2d7370616e6e696e672d74726565732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094206d696e696d756d2d7370616e6e696e672d74726565732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094206d6f6e6f746f6e69632d737461636b2d31 USING utf8mb4),
  CONVERT(0x340a352034203320320a USING utf8mb4),
  CONVERT(0x302030203020300a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6d6f6e6f746f6e69632d737461636b2d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094206d6f6e6f746f6e69632d737461636b2d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094206d6f6e6f746f6e69632d737461636b2d32 USING utf8mb4),
  CONVERT(0x3120310a2d370a USING utf8mb4),
  CONVERT(0x2d370a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x6d6f6e6f746f6e69632d737461636b2d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094206d6f6e6f746f6e69632d737461636b2d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094207072656669782d73756d732d31 USING utf8mb4),
  CONVERT(0x3320320a2d312032202d330a3020310a3120320a USING utf8mb4),
  CONVERT(0x310a2d310a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x7072656669782d73756d732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094207072656669782d73756d732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094207072656669782d73756d732d32 USING utf8mb4),
  CONVERT(0x3420300a31202d312031202d310a USING utf8mb4),
  CONVERT(0x340a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x7072656669782d73756d732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094207072656669782d73756d732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942070726f626c656d2d736f6c76696e672d7061747465726e732d31 USING utf8mb4),
  CONVERT(0x0a USING utf8mb4),
  CONVERT(0x300a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x70726f626c656d2d736f6c76696e672d7061747465726e732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942070726f626c656d2d736f6c76696e672d7061747465726e732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942070726f626c656d2d736f6c76696e672d7061747465726e732d32 USING utf8mb4),
  CONVERT(0x3220320a3120310a USING utf8mb4),
  CONVERT(0x5945530a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x70726f626c656d2d736f6c76696e672d7061747465726e732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942070726f626c656d2d736f6c76696e672d7061747465726e732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094207175657565732d616e642d6465717565732d31 USING utf8mb4),
  CONVERT(0x3120360a454e5120310a454e5120320a4445510a454e5120330a46524f4e540a454d5054590a USING utf8mb4),
  CONVERT(0x4f4b0a46554c4c0a310a4f4b0a330a46414c53450a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x7175657565732d616e642d6465717565732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094207175657565732d616e642d6465717565732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e28094207175657565732d616e642d6465717565732d32 USING utf8mb4),
  CONVERT(0x616162620a USING utf8mb4),
  CONVERT(0x612023206220230a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x7175657565732d616e642d6465717565732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e28094207175657565732d616e642d6465717565732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420717569636b736f72742d31 USING utf8mb4),
  CONVERT(0x310a350a USING utf8mb4),
  CONVERT(0x350a300a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x717569636b736f72742d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420717569636b736f72742d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420717569636b736f72742d32 USING utf8mb4),
  CONVERT(0x340a322032203220320a USING utf8mb4),
  CONVERT(0x322032203220320a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x717569636b736f72742d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420717569636b736f72742d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420726563757273696f6e2d31 USING utf8mb4),
  CONVERT(0x300a0a USING utf8mb4),
  CONVERT(0x300a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x726563757273696f6e2d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420726563757273696f6e2d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420726563757273696f6e2d32 USING utf8mb4),
  CONVERT(0x300a USING utf8mb4),
  CONVERT(0x2d0a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x726563757273696f6e2d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420726563757273696f6e2d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942073686f72746573742d70617468732d31 USING utf8mb4),
  CONVERT(0x3320310a30203120340a300a USING utf8mb4),
  CONVERT(0x30203420494e460a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x73686f72746573742d70617468732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942073686f72746573742d70617468732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942073686f72746573742d70617468732d32 USING utf8mb4),
  CONVERT(0x3320320a30203120320a312032202d310a300a USING utf8mb4),
  CONVERT(0x4e4f20524541434841424c45204e45474154495645204359434c450a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x73686f72746573742d70617468732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942073686f72746573742d70617468732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420736c6964696e672d77696e646f772d31 USING utf8mb4),
  CONVERT(0x3320330a2d35202d32202d390a USING utf8mb4),
  CONVERT(0x2d31360a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x736c6964696e672d77696e646f772d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420736c6964696e672d77696e646f772d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420736c6964696e672d77696e646f772d32 USING utf8mb4),
  CONVERT(0x61f09f9982610a USING utf8mb4),
  CONVERT(0x320a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x736c6964696e672d77696e646f772d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420736c6964696e672d77696e646f772d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420736f7274696e672d66756e64616d656e74616c732d31 USING utf8mb4),
  CONVERT(0x300a0a USING utf8mb4),
  CONVERT(0x0a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x736f7274696e672d66756e64616d656e74616c732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420736f7274696e672d66756e64616d656e74616c732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420736f7274696e672d66756e64616d656e74616c732d32 USING utf8mb4),
  CONVERT(0x330a3520410a3520420a3420430a USING utf8mb4),
  CONVERT(0x43204120420a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x736f7274696e672d66756e64616d656e74616c732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420736f7274696e672d66756e64616d656e74616c732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420737461636b732d31 USING utf8mb4),
  CONVERT(0x285b295d0a USING utf8mb4),
  CONVERT(0x4e4f0a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x737461636b732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420737461636b732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420737461636b732d32 USING utf8mb4),
  CONVERT(0x330a33203220310a USING utf8mb4),
  CONVERT(0x2d31202d31202d310a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x737461636b732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420737461636b732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420737472696e67732d31 USING utf8mb4),
  CONVERT(0x2121210a USING utf8mb4),
  CONVERT(0x5945530a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x737472696e67732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420737472696e67732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420737472696e67732d32 USING utf8mb4),
  CONVERT(0x616162620a USING utf8mb4),
  CONVERT(0x2d310a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x737472696e67732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420737472696e67732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420746f706f6c6f676963616c2d736f72742d31 USING utf8mb4),
  CONVERT(0x3320300a USING utf8mb4),
  CONVERT(0x504f535349424c450a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x746f706f6c6f676963616c2d736f72742d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420746f706f6c6f676963616c2d736f72742d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420746f706f6c6f676963616c2d736f72742d32 USING utf8mb4),
  CONVERT(0x3420320a3120330a3020330a USING utf8mb4),
  CONVERT(0x302031203220330a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x746f706f6c6f676963616c2d736f72742d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420746f706f6c6f676963616c2d736f72742d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420747265652d74726176657273616c732d31 USING utf8mb4),
  CONVERT(0x300a0a USING utf8mb4),
  CONVERT(0x0a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x747265652d74726176657273616c732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420747265652d74726176657273616c732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420747265652d74726176657273616c732d32 USING utf8mb4),
  CONVERT(0x330a31203220330a USING utf8mb4),
  CONVERT(0x310a3320320a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x747265652d74726176657273616c732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420747265652d74726176657273616c732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942074726965732d31 USING utf8mb4),
  CONVERT(0x3120320a6361740a63610a646f670a USING utf8mb4),
  CONVERT(0x5945530a4e4f0a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x74726965732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942074726965732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942074726965732d32 USING utf8mb4),
  CONVERT(0x340a534541524348206361740a494e53455254206361740a534541524348206361740a5052454649582063610a USING utf8mb4),
  CONVERT(0x4e4f0a5945530a5945530a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x74726965732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942074726965732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942074776f2d706f696e746572732d31 USING utf8mb4),
  CONVERT(0x3320390a31203220330a USING utf8mb4),
  CONVERT(0x4e4f0a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x74776f2d706f696e746572732d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942074776f2d706f696e746572732d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e280942074776f2d706f696e746572732d32 USING utf8mb4),
  CONVERT(0x3320320a32203220320a USING utf8mb4),
  CONVERT(0x300a0a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x74776f2d706f696e746572732d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e280942074776f2d706f696e746572732d32 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420756e696f6e2d66696e642d31 USING utf8mb4),
  CONVERT(0x3320330a53414d45203020310a554e494f4e203020310a53414d45203020310a USING utf8mb4),
  CONVERT(0x4e4f0a5945530a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x756e696f6e2d66696e642d31 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420756e696f6e2d66696e642d31 USING utf8mb4));

INSERT INTO dsa_exercise_test_cases
  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
SELECT e.id,
  CONVERT(0x447261667420626f756e6461727920e2809420756e696f6e2d66696e642d32 USING utf8mb4),
  CONVERT(0x3320320a3020310a3120320a USING utf8mb4),
  CONVERT(0x4e4f4e450a USING utf8mb4),
  TRUE,1,'DRAFT'
FROM dsa_exercises e
WHERE e.slug=CONVERT(0x756e696f6e2d66696e642d32 USING utf8mb4) AND e.status='DRAFT'
  AND EXISTS (SELECT 1 FROM dsa_exercise_judge_configs cfg WHERE cfg.exercise_id=e.id AND cfg.status='DRAFT')
  AND (SELECT COUNT(*) FROM dsa_exercise_test_cases current_cases WHERE current_cases.exercise_id=e.id) < 50
  AND NOT EXISTS (SELECT 1 FROM dsa_exercise_test_cases existing WHERE existing.exercise_id=e.id AND existing.title=CONVERT(0x447261667420626f756e6461727920e2809420756e696f6e2d66696e642d32 USING utf8mb4));

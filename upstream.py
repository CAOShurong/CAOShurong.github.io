"""Selected public upstream work. The snapshot counts exclude author-owned repositories."""
from urllib.parse import urlencode

SEARCH = 'https://github.com/search?' + urlencode({
    'q': 'author:CAOShurong is:public is:pr is:merged -user:CAOShurong merged:<=2026-12-02',
    'type': 'pullrequests',
})
SNAPSHOT = (161, 79, '2026-12-02')

FEATURES = [
    dict(name='scikit-rf', repo='scikit-rf/scikit-rf', number=1483, date='2026-11-27',
         field=('RF calibration', '射频校准'),
         title=('Choosing the right transmission root', '跨过相位边界，选对传输根'),
         summary=('When the estimated and true phases fall on opposite sides of ±180°, a thru–reflect–line calibration can pick the wrong root. Comparing both reciprocal roots with the complex transmission estimate preserves the lossy solution.',
                  '在直通–反射–传输线（TRL）校准中，相位跨过 ±180° 时可能误选倒数根。将两个候选根分别与复数传输估计比较，就能保留符合线路损耗的解。'),
         image='upstream-rf.webp',
         alt=('Complex-plane schematic comparing a transmission estimate with two reciprocal roots.',
              '复平面示意图，展示传输估计值与两个互为倒数的候选根。'),
         release='https://github.com/scikit-rf/scikit-rf/releases/tag/v2.3.0', version='v2.3.0'),
    dict(name='GDSTK', repo='heitzmann/gdstk', number=334, date='2026-10-16',
         field=('Chip layout', '芯片版图'),
         title=('Moving a layout array without changing its geometry', '移动版图阵列，保持几何关系'),
         summary=('A rectangular array in a GDSII layout could change classification when moved away from the origin. Measuring its defining vectors relative to the array origin makes the result independent of placement.',
                  'GDSII 版图中的矩形阵列在平移后可能被误判。以阵列自身的原点为基准判断两个方向向量，同一结构放在芯片的不同位置也能得到一致的识别结果。'),
         image='upstream-layout.webp',
         alt=('Schematic of two translated layout arrays with the same pair of defining vectors.',
              '两个经过平移的版图阵列具有相同的两个方向向量。')),
    dict(name='Bluesky Adaptive', repo='bluesky/bluesky-adaptive', number=149, date='2026-11-30',
         field=('Autonomous experiments', '自动化实验'),
         title=('Planning scans around what actually moves', '按执行器的实际行程安排扫描'),
         summary=('An experiment can specify more parameters than its motors control. Batch acquisition now orders moves using actuator coordinates and keeps externally controlled settings attached to each suggestion.',
                  '一次实验建议可能包含多个参数，其中只有一部分由执行器控制。批量采集现在按执行器坐标规划行程，同时为每个建议保留其外部控制参数。'),
         image='upstream-acquisition.webp',
         alt=('Schematic scan route between actuator positions, with an external setting attached to each point.',
              '按执行器坐标规划的扫描路径，每个位置保留各自的外部参数。')),
]

ADDITIONAL = [
    ('gdsfactory', 'gdsfactory/gdsfactory', 4861, '2026-11-05',
     'Importing photonic layouts with duplicate cell names', '导入含同名器件单元的光子版图',
     'When a top cell already exists in the active layout, the import can rename the incoming cell and preserve the original.',
     '当导入的顶层单元与现有版图重名时，可为新单元分配独立名称，保留原有单元。'),
    ('pyxem', 'pyxem/pyxem', 1196, '2026-11-08',
     'Recovering strain from sheared diffraction data', '从含剪切的衍射数据恢复应变',
     'Inverting the in-plane reciprocal stretch tensor recovers the normal and shear strain components together.',
     '对倒空间的面内伸长张量求逆，使法向应变与剪切应变在同一次计算中保持一致。'),
    ('OpenMDAO', 'OpenMDAO/OpenMDAO', 3850, '2026-11-30',
     'Compiling JAX models on their first evaluation', '让 JAX 模型在首次求值时编译',
     'Preparing the primal calculation during final setup enables JIT compilation even when a model never requests derivatives.',
     '在模型配置完成时准备原始计算函数，即使没有请求导数，首次求值也能使用即时编译。'),
    ('FabIO', 'silx-kit/fabio', 686, '2026-11-16',
     'Packing detector masks with NumPy', '用 NumPy 打包探测器掩膜',
     'Fit2D masks now use vectorized bit packing and unpacking while retaining the original bit order and row padding.',
     '用向量化的位打包和解包读写 Fit2D 掩膜，同时保留原有的位序与行填充。'),
    ('PyTables', 'PyTables/PyTables', 1412, '2026-11-16',
     'Reading variable-length HDF5 data stored without chunks', '读取未分块存储的 HDF5 变长数据',
     'Numeric variable-length arrays stored in contiguous or compact HDF5 datasets can now be read through PyTables.',
     '连续或紧凑存储的 HDF5 数值变长数组，现在也可以通过 PyTables 读取。'),
]

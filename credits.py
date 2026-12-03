"""Selected upstream acknowledgements, and links to the underlying work."""
from html import escape
from functools import cache
from hashlib import sha256
from pathlib import Path
from upstream import ADDITIONAL, COVERS, GROUPS, HOME_SELECTION, LEAD, SEARCH, SNAPSHOT, STORIES

CREDITS = [
    dict(name='GitHub MCP Server', label=('Official release · v1.12.0', '官方发布记录 · v1.12.0'),
         summary=('Enabled URL-based feature flags for headerless hosted connections, while preserving OAuth query handling.', '为无自定义请求头的托管连接加入 URL 功能开关，并保持 OAuth 查询参数处理的一致性。'),
         source='https://github.com/github/github-mcp-server/releases/tag/v1.12.0', pr='https://github.com/github/github-mcp-server/pull/3146',
         credit=('Named in the release’s New Contributors section.', '在该版本的 New Contributors 栏目中获得署名。')),
    dict(name='CycloneDX', label=('Official contributor directory', '官网贡献者名录'),
         summary=('Improved XML schema loading for encoded filesystem paths in the CycloneDX Python library.', '改进 CycloneDX Python 库对编码文件路径的 XML Schema 加载处理。'),
         source='https://cyclonedx.org/participate/contributors/', pr='https://github.com/CycloneDX/cyclonedx-python-lib/pull/1028',
         credit=('Listed by account name and university in the project’s contributor directory.', '项目官网贡献者名录列出账号，并标注 CUHK。')),
    dict(name='rclone', label=('Official changelog', '官方更新日志'),
         summary=('Made S3 multipart uploads retry when a successful response omits the required ETag.', '当 S3 分块上传返回成功却缺少必要的 ETag 时，将其识别为可重试错误。'),
         source='https://rclone.org/changelog/#:~:text=Treat%20UploadPart%20success%20without%20ETag', pr='https://github.com/rclone/rclone/pull/9823',
         directory='https://rclone.org/authors/#contributors',
         credit=('The S3 changelog credits the fix directly to CAOShurong.', '官方 S3 更新记录直接署名 CAOShurong。')),
    dict(name='tox', label=('Official release history', '官方版本历史'),
         summary=('Provisioned the requested tox version before reading env_list, allowing newer configuration syntax to work correctly.', '在读取 env_list 之前准备所需的 tox 版本，使新版本配置语法能够正确解析。'),
         source='https://tox.wiki/en/4.60.0/changelog.html', pr='https://github.com/tox-dev/tox/pull/4022',
         credit=('The project’s release history names the contributor alongside the fix.', '项目版本历史在修复条目中标注贡献者账号。')),
]

CREDITS.extend([
    dict(name='Plotly.js', label=('Official changelog · two acknowledgements', '官方更新日志 · 两处致谢'),
         summary=('Fixed numeric color ordering in parallel-categories bundles and clarified axis spike behavior across hover modes.', '修复平行类别图中数值颜色的排序，并明确不同悬停模式下坐标轴尖峰线的行为。'),
         source='https://github.com/plotly/plotly.js/blob/main/CHANGELOG.md', pr='https://github.com/plotly/plotly.js/pull/7959',
         extra='https://github.com/plotly/plotly.js/pull/7981',
         credit=('Two changelog entries credit these contributions by account name.', '两条更新记录直接署名账号，分别对应数值排序修复与文档改进。')),
    dict(name='Syft', label=('Official release · v1.51.1', '官方发布记录 · v1.51.1'),
         summary=('Extended binary detection for multi-architecture ingress-nginx, improving software identification in generated SBOMs.', '扩展多架构 ingress-nginx 的二进制识别，改善软件物料清单中的组件识别。'),
         source='https://github.com/anchore/syft/releases/tag/v1.51.1', pr='https://github.com/anchore/syft/pull/5179',
         credit=('The release names CAOShurong beside the merged fix.', '正式发布记录在已合并的修复旁标注 CAOShurong。')),
    dict(name='TheELNFileFormat', label=('Upstream example · BenchLineage', '上游收录示例 · BenchLineage'),
         summary=('Contributed a reproducible BenchLineage exchange archive demonstrating the mapping from research provenance to the ELN file format.', '贡献可复现的 BenchLineage 交换档案示例，展示科研溯源信息与 ELN 文件格式之间的映射。'),
         source='https://github.com/TheELNConsortium/TheELNFileFormat/tree/master/examples/BenchLineage', pr='https://github.com/TheELNConsortium/TheELNFileFormat/pull/152',
         credit=('The official repository hosts the example and links to BenchLineage, its documentation and package.', '官方仓库直接收录示例，并链接至 BenchLineage 仓库、文档与软件包。')),
])
CREDITS.append(dict(name='eLabFTW', label=('Upstream integration test', '上游集成测试'),
    summary=('Added a BenchLineage archive to the electronic lab notebook’s import tests, covering experiment creation and 20 linked uploads.', '将 BenchLineage 档案纳入电子实验记录平台的导入测试，覆盖实验创建与 20 个关联附件。'),
    source='https://github.com/elabftw/elabftw/blob/master/tests/unit/Import/ElnTest.php',
    pr='https://github.com/elabftw/elabftw/pull/7267',
    credit=('The merged test and fixture are retained in the project’s official repository.', '已合并的测试与示例档案保留在项目官方仓库中。')))

CREDITS.insert(0, dict(name='npTDMS', label=('Release 1.13.0', '版本 1.13.0'),
    summary=('Prevented 32-bit overflow when calculating the size of large DAQmx acquisition chunks.',
             '修复大批量 DAQmx 采集数据在计算分块大小时出现的 32 位整数溢出。'),
    source='https://github.com/adamreeve/npTDMS/releases/tag/1.13.0',
    pr='https://github.com/adamreeve/npTDMS/pull/373',
    credit=('Listed under New Contributors for this fix.', '项目在 New Contributors 栏目为这项修复署名。')))


def citation(href, label):
    return f'<a href="{escape(href, quote=True)}">{escape(label)}</a>'


@cache
def illustration(filename):
    asset = Path(__file__).resolve().parent / 'assets' / filename
    return f'/assets/{filename}?v={sha256(asset.read_bytes()).hexdigest()[:10]}'


def cover_gallery(lang):
    route = '/zh/recognition/' if lang else '/recognition/'
    tiles = []
    for key, (filename, alt, _) in COVERS.items():
        item = STORIES[key]
        label = ('Enlarge cover', '放大封面')[lang] + ' · ' + item['name']
        tiles.append(f'''<a class="cover-tile" href="{illustration(filename)}" aria-label="{escape(label)}"
            data-story="{route}#{key}" data-project="{escape(item['name'])}">
          <img src="{illustration(filename)}" width="1100" height="660" alt="{escape(alt[lang])}">
          <span class="cover-caption"><strong>{escape(item['name'])}</strong><span>{escape(item['field'][lang])}</span></span>
          <span class="cover-enlarge" aria-hidden="true">+</span></a>''')
    return f'''<section class="cover-gallery" id="covers" aria-labelledby="covers-title">
      <div class="cover-heading"><h2 id="covers-title">{('Open-source cover art', '开源贡献 · 概念封面')[lang]}</h2>
      {citation(route, ('All contributions', '全部贡献')[lang] + ' →')}</div>
      <div class="cover-grid">{''.join(tiles)}</div></section>'''


def story(key, lang, lead=False):
    item = STORIES[key]
    pr = f"https://github.com/{item['repo']}/pull/{item['number']}"
    reference = citation(pr, f"PR #{item['number']}")
    if item.get('release'):
        version, release = item['release']
        reference += citation(release, ('Release credit · ', '发布署名 · ')[lang] + version)
    filename = illustration(f"upstream-{item['image']}.webp")
    zoom = ('Enlarge illustration', '放大示意图')[lang] + ' · ' + item['name']
    display, alt, mark, diagram = filename, item['alt'][lang], '+', ''
    if key in COVERS:
        cover_file, cover_alt, diagram_label = COVERS[key]
        display, alt = illustration(cover_file), cover_alt[lang]
        mark = ('Cover art · Enlarge', '概念封面 · 放大')[lang]
        zoom = mark + ' · ' + item['name']
        diagram = f'<a class="up-diagram-link" href="{filename}" data-detail-alt="{escape(item["alt"][lang])}" aria-label="{escape(diagram_label[lang])}">{escape(diagram_label[lang])} ↗</a>'
    result = f'<p class="up-result">{escape(item["result"][lang])}</p>' if 'result' in item else ''
    return f"""<article class="up-story{' up-lead' if lead else ''}" id="{key}">
      <div class="up-visual"><a class="up-plate" href="{display}" aria-label="{escape(zoom)}">
        <img src="{display}" alt="{escape(alt)}" loading="lazy" width="900" height="540">
        <span class="{'up-cover-credit' if diagram else 'up-zoom'}" aria-hidden="true">{mark}</span></a>{diagram}</div>
      <div class="up-story-text"><div class="up-meta"><b>{escape(item['name'])}</b><span>{escape(item['field'][lang])}</span></div>
        <h3>{citation(pr, item['title'][lang])}</h3>
        <p class="up-description">{escape(item['summary'][lang])}</p>{result}
        <div class="up-links">{reference}<time datetime="{item['date']}">{item['date']}</time></div>
      </div></article>"""


def home_gallery(lang):
    route = '/zh/recognition/' if lang else '/recognition/'
    entries = []
    for key in HOME_SELECTION:
        item = STORIES[key]
        filename = COVERS[key][0] if key in COVERS else 'upstream-' + item['image'] + '.webp'
        alt = COVERS[key][1][lang] if key in COVERS else item['alt'][lang]
        entries.append(f"""<a href="{route}#{key}" class="up-preview">
            <img src="{illustration(filename)}" loading="lazy" alt="{escape(alt)}" width="900" height="540">
            <span><b>{escape(item['name'])}</b><strong>{escape(item['title'][lang])}</strong></span></a>""")
    more = ('Explore all illustrated contributions', '浏览全部图解贡献')[lang]
    return f'<div class="up-home">{story(LEAD, lang, lead=True)}<div class="up-previews">{"".join(entries)}{citation(route, more)}</div></div>'


def engineering_record(item, lang):
    name, repo, number, date, en_title, zh_title, en_text, zh_text = item
    href = f'https://github.com/{repo}/pull/{number}'
    return f"""<article class="up-entry"><div class="up-entry-source">{name}<time datetime="{date}">{date}</time></div>
      <div><h3>{citation(href, (en_title, zh_title)[lang])}</h3><p>{(en_text, zh_text)[lang]}</p></div>
      <div class="up-links">{citation(href, f'PR #{number}')}</div></article>"""


def credit_record(item, lang):
    ref = citation(item['source'], item['label'][lang])
    if item.get('directory'):
        ref += citation(item['directory'], ('Contributor directory', '官网贡献者名录')[lang])
    label = f"PR #{item['pr'].rsplit('/', 1)[1]}"
    ref += citation(item['pr'], label)
    if item.get('extra'):
        ref += citation(item['extra'], 'PR #' + item['extra'].rsplit('/', 1)[1])
    return f"""<article class="up-credit"><h3>{item['name']}</h3><p>{item['summary'][lang]}</p>
      <p class="up-proof">{item['credit'][lang]}</p><div class="up-links">{ref}</div></article>"""


def cards(lang, full=True):
    total, repos, date = SNAPSHOT
    count = (f'{total} merged pull requests across {repos} upstream repositories',
             f'{repos} 个上游仓库合并了我的 {total} 个 PR')[lang]
    profile = citation('https://github.com/CAOShurong', '@CAOShurong')
    snapshot = f"""<div class="up-census"><span>{citation(SEARCH, count)}</span>
        <span class="up-attribution">{profile} · <time datetime="{date}">{date}</time></span></div>"""
    if not full:
        featured_names = {'npTDMS', 'GitHub MCP Server', 'CycloneDX'}
        name_links = [citation(STORIES['scikit-rf']['release'][1], 'scikit-rf')]
        name_links.extend(citation(item['source'], item['name']) for item in CREDITS if item['name'] in featured_names)
        return snapshot + home_gallery(lang) + '<div class="up-names"><strong>' + ('Named contributor', '上游贡献者署名')[lang] + '</strong> ' + ' · '.join(name_links) + '</div>'
    jumps = [citation('#' + key, title[lang]) for key, title, _ in GROUPS]
    jumps.insert(0, citation(('/zh/' if lang else '/') + '#covers', ('Cover art', '概念封面')[lang]))
    jumps.append(citation('#upstream-credits', ('Project credits', '上游署名')[lang]))
    stories = '<nav class="up-jumps" aria-label="' + ('Contribution topics', '按贡献主题跳转')[lang] + '">' + ''.join(jumps) + '</nav>'
    stories += story(LEAD, lang, lead=True)
    for key, title, projects in GROUPS:
        stories += f'<section class="up-section up-gallery" id="{key}"><h2>{title[lang]}</h2><div class="up-stories">'
        stories += ''.join(story(project, lang) for project in projects) + '</div></section>'
    selected = '<section class="up-section"><h2>' + ('More selected work', '更多代表工作')[lang] + '</h2>'
    selected += ''.join(engineering_record(x, lang) for x in ADDITIONAL) + '</section>'
    names = '<section class="up-section" id="upstream-credits"><h2>' + ('Upstream credits and project records', '上游署名与项目收录')[lang] + '</h2>'
    names += '<div class="up-credits">' + ''.join(credit_record(x, lang) for x in CREDITS) + '</div></section>'
    return snapshot + stories + selected + names

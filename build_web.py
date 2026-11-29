import json

with open('seminars.json', 'r', encoding='utf-8') as f:
    seminars = json.load(f)

json_str = json.dumps(seminars, ensure_ascii=False)

html_template = f'''<!DOCTYPE html>
<html lang="zh-TW">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>全國教師在職進修研習導覽 (115/11/30 ~ 115/12/06)</title>
  <!-- Tailwind CSS CDN -->
  <script src="https://cdn.tailwindcss.com"></script>
  <!-- FontAwesome -->
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;600;700&display=swap');
    body {{
      font-family: 'Noto Sans TC', sans-serif;
      background-color: #f8fafc;
    }}
    .zebra-odd {{
      background-color: #f1f5f9;
    }}
    .zebra-odd:hover, tr:hover {{
      background-color: #e2e8f0 !important;
    }}
    .custom-scrollbar::-webkit-scrollbar {{
      width: 6px;
      height: 6px;
    }}
    .custom-scrollbar::-webkit-scrollbar-thumb {{
      background: #cbd5e1;
      border-radius: 4px;
    }}
  </style>
</head>
<body class="min-h-screen text-slate-800 flex flex-col">

  <!-- Header Banner -->
  <header class="bg-gradient-to-r from-slate-900 via-indigo-950 to-blue-900 text-white shadow-lg sticky top-0 z-30">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-5">
      <div class="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
        <div>
          <div class="flex items-center gap-2 mb-1">
            <span class="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-blue-500/20 text-blue-300 border border-blue-400/30">
              115學年度教師進修
            </span>
            <span class="text-xs text-slate-300">
              <i class="fa-regular fa-calendar mr-1"></i>115/11/30 ~ 115/12/06
            </span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold tracking-tight text-white flex items-center gap-3">
            <i class="fa-solid fa-graduation-cap text-indigo-400"></i>
            全國教師研習檢索導覽
          </h1>
          <p class="text-sm text-slate-300 mt-1">
            涵蓋 AI・Canva・Gemini・影音・科技領域・生活科技・資訊科技研習彙整
          </p>
        </div>

        <!-- Quick Links -->
        <div class="flex flex-wrap items-center gap-2.5">
          <a href="全國教師在職進修研習_1151130_1151206.xlsx" download
             class="inline-flex items-center gap-2 px-3.5 py-2 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-medium shadow-sm transition">
            <i class="fa-solid fa-file-excel"></i>
            下載 Excel
          </a>
          <a href="https://github.com/yaoshuchin/inservice-ai-tech-1151130" target="_blank"
             class="inline-flex items-center gap-2 px-3.5 py-2 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 text-xs font-medium transition">
            <i class="fa-brands fa-github"></i>
            GitHub
          </a>
          <a href="https://drive.google.com/drive/folders/1ou_AvKgMuXrRSIFRyA0QD0lwtScBkYPz" target="_blank"
             class="inline-flex items-center gap-2 px-3.5 py-2 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-medium shadow-sm transition">
            <i class="fa-brands fa-google-drive"></i>
            雲端硬碟
          </a>
        </div>
      </div>
    </div>
  </header>

  <!-- Main Container -->
  <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 flex-1 w-full">

    <!-- KPI Stats Cards -->
    <div class="grid grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-4 mb-6">
      <div onclick="setTab('all')" class="cursor-pointer bg-white p-4 rounded-xl shadow-sm border border-slate-200 hover:border-indigo-400 transition group">
        <div class="flex items-center justify-between">
          <span class="text-xs font-medium text-slate-500">全部研習</span>
          <span class="w-8 h-8 rounded-lg bg-indigo-50 text-indigo-600 flex items-center justify-center text-sm group-hover:scale-110 transition">
            <i class="fa-solid fa-list-check"></i>
          </span>
        </div>
        <div class="text-2xl font-bold text-slate-900 mt-2" id="kpi-all">240</div>
        <div class="text-[11px] text-slate-400 mt-0.5">完整彙整活動</div>
      </div>

      <div onclick="setTab('ai')" class="cursor-pointer bg-white p-4 rounded-xl shadow-sm border border-slate-200 hover:border-purple-400 transition group">
        <div class="flex items-center justify-between">
          <span class="text-xs font-medium text-slate-500">AI / 生成式</span>
          <span class="w-8 h-8 rounded-lg bg-purple-50 text-purple-600 flex items-center justify-center text-sm group-hover:scale-110 transition">
            <i class="fa-solid fa-robot"></i>
          </span>
        </div>
        <div class="text-2xl font-bold text-purple-700 mt-2" id="kpi-ai">143</div>
        <div class="text-[11px] text-slate-400 mt-0.5">ChatGPT/Gemini/AI應用</div>
      </div>

      <div onclick="setTab('online')" class="cursor-pointer bg-white p-4 rounded-xl shadow-sm border border-slate-200 hover:border-emerald-400 transition group">
        <div class="flex items-center justify-between">
          <span class="text-xs font-medium text-slate-500">線上 / 混成</span>
          <span class="w-8 h-8 rounded-lg bg-emerald-50 text-emerald-600 flex items-center justify-center text-sm group-hover:scale-110 transition">
            <i class="fa-solid fa-video"></i>
          </span>
        </div>
        <div class="text-2xl font-bold text-emerald-700 mt-2" id="kpi-online">42</div>
        <div class="text-[11px] text-slate-400 mt-0.5">Meet/Teams遠距研習</div>
      </div>

      <div onclick="setTab('tech')" class="cursor-pointer bg-white p-4 rounded-xl shadow-sm border border-slate-200 hover:border-sky-400 transition group">
        <div class="flex items-center justify-between">
          <span class="text-xs font-medium text-slate-500">科技 / 生科 / 資科</span>
          <span class="w-8 h-8 rounded-lg bg-sky-50 text-sky-600 flex items-center justify-center text-sm group-hover:scale-110 transition">
            <i class="fa-solid fa-microchip"></i>
          </span>
        </div>
        <div class="text-2xl font-bold text-sky-700 mt-2" id="kpi-tech">128</div>
        <div class="text-[11px] text-slate-400 mt-0.5">科技中心與專題課程</div>
      </div>
    </div>

    <!-- Filter & Navigation Bar -->
    <div class="bg-white rounded-xl shadow-sm border border-slate-200 p-4 mb-6">
      <!-- Tabs -->
      <div class="flex flex-wrap items-center gap-2 border-b border-slate-100 pb-3 mb-3">
        <button id="tab-all" onclick="setTab('all')"
                class="tab-btn px-4 py-2 rounded-lg text-xs font-semibold bg-indigo-600 text-white transition flex items-center gap-1.5 shadow-sm">
          <i class="fa-solid fa-table-list"></i>
          <span>以上全部</span>
          <span class="bg-indigo-700 text-white text-[10px] px-1.5 py-0.2 rounded-full" id="badge-all">240</span>
        </button>

        <button id="tab-ai" onclick="setTab('ai')"
                class="tab-btn px-4 py-2 rounded-lg text-xs font-semibold bg-slate-100 text-slate-700 hover:bg-slate-200 transition flex items-center gap-1.5">
          <i class="fa-solid fa-microchip-ai"></i>
          <span>AI 專區</span>
          <span class="bg-slate-200 text-slate-700 text-[10px] px-1.5 py-0.2 rounded-full" id="badge-ai">143</span>
        </button>

        <button id="tab-online" onclick="setTab('online')"
                class="tab-btn px-4 py-2 rounded-lg text-xs font-semibold bg-slate-100 text-slate-700 hover:bg-slate-200 transition flex items-center gap-1.5">
          <i class="fa-solid fa-headset"></i>
          <span>線上研習</span>
          <span class="bg-slate-200 text-slate-700 text-[10px] px-1.5 py-0.2 rounded-full" id="badge-online">42</span>
        </button>

        <button id="tab-tech" onclick="setTab('tech')"
                class="tab-btn px-4 py-2 rounded-lg text-xs font-semibold bg-slate-100 text-slate-700 hover:bg-slate-200 transition flex items-center gap-1.5">
          <i class="fa-solid fa-screwdriver-wrench"></i>
          <span>科技、生活科技、資訊科技</span>
          <span class="bg-slate-200 text-slate-700 text-[10px] px-1.5 py-0.2 rounded-full" id="badge-tech">128</span>
        </button>
      </div>

      <!-- Search & Filters -->
      <div class="flex flex-col sm:flex-row items-center gap-3">
        <!-- Search input -->
        <div class="relative flex-1 w-full">
          <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none text-slate-400">
            <i class="fa-solid fa-magnifying-glass text-xs"></i>
          </div>
          <input type="text" id="search-input" oninput="handleSearch()"
                 placeholder="搜尋研習名稱、講師姓名、辦理學校、課程簡介、地點..."
                 class="w-full pl-9 pr-8 py-2 rounded-lg border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent bg-slate-50 hover:bg-white transition" />
          <button id="clear-search" onclick="clearSearch()" class="hidden absolute inset-y-0 right-0 pr-3 flex items-center text-slate-400 hover:text-slate-600">
            <i class="fa-solid fa-circle-xmark text-xs"></i>
          </button>
        </div>

        <!-- Mode filter -->
        <div class="w-full sm:w-auto flex items-center gap-2">
          <select id="mode-filter" onchange="handleSearch()"
                  class="w-full sm:w-auto px-3 py-2 rounded-lg border border-slate-200 text-xs font-medium text-slate-700 bg-slate-50 focus:outline-none focus:ring-2 focus:ring-indigo-500">
            <option value="">全部授課形式</option>
            <option value="線上">僅看線上</option>
            <option value="實體">僅看實體</option>
            <option value="混成">僅看混成</option>
          </select>

          <!-- Result Counter -->
          <div class="text-xs text-slate-500 whitespace-nowrap px-2">
            共 <span id="filtered-count" class="font-bold text-indigo-600">240</span> 筆
          </div>
        </div>
      </div>
    </div>

    <!-- Seminar Table (Desktop) -->
    <div class="bg-white rounded-xl shadow-sm border border-slate-200 overflow-hidden hidden md:block">
      <div class="overflow-x-auto max-h-[720px] custom-scrollbar">
        <table class="w-full text-left border-collapse text-xs">
          <thead class="bg-slate-900 text-white sticky top-0 z-10 shadow-sm">
            <tr>
              <th class="py-3.5 px-3 font-semibold text-center w-12">序</th>
              <th class="py-3.5 px-3 font-semibold w-28">日期</th>
              <th class="py-3.5 px-4 font-semibold min-w-[220px]">研習名稱</th>
              <th class="py-3.5 px-3 font-semibold w-24 text-center">形式</th>
              <th class="py-3.5 px-3 font-semibold min-w-[130px]">分類標籤</th>
              <th class="py-3.5 px-3 font-semibold w-24">講師</th>
              <th class="py-3.5 px-3 font-semibold min-w-[160px]">辦理單位</th>
              <th class="py-3.5 px-3 font-semibold text-center w-28">操作 / 連結</th>
            </tr>
          </thead>
          <tbody id="table-body" class="divide-y divide-slate-200 text-slate-700">
            <!-- Dynamically Rendered -->
          </tbody>
        </table>
      </div>
    </div>

    <!-- Seminar Cards (Mobile) -->
    <div class="grid grid-cols-1 gap-3 md:hidden" id="cards-container">
      <!-- Dynamically Rendered -->
    </div>

    <!-- Empty State -->
    <div id="empty-state" class="hidden text-center py-16 bg-white rounded-xl border border-slate-200 my-4">
      <div class="w-16 h-16 bg-slate-100 rounded-full flex items-center justify-center mx-auto text-slate-400 text-2xl mb-3">
        <i class="fa-solid fa-inbox"></i>
      </div>
      <h3 class="text-base font-semibold text-slate-700">沒有符合條件的研習活動</h3>
      <p class="text-xs text-slate-400 mt-1">請嘗試調整關鍵字或重設篩選條件</p>
      <button onclick="resetFilters()" class="mt-4 px-4 py-1.5 rounded-lg bg-indigo-50 text-indigo-600 hover:bg-indigo-100 text-xs font-semibold transition">
        重設搜尋
      </button>
    </div>

  </main>

  <!-- Footer -->
  <footer class="bg-white border-t border-slate-200 py-6 mt-auto">
    <div class="max-w-7xl mx-auto px-4 text-center text-xs text-slate-500">
      <p>教育部全國教師在職進修資訊網 研習活動自動化檢索系統</p>
      <p class="mt-1 text-slate-400">研習資料即時採集自全教網・版權歸教育部及各開課單位所有</p>
    </div>
  </footer>

  <!-- Detail Modal -->
  <div id="detail-modal" class="fixed inset-0 bg-slate-900/60 backdrop-blur-sm z-50 hidden flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl shadow-2xl max-w-2xl w-full max-h-[88vh] flex flex-col overflow-hidden animate-fade-in">
      <div class="p-5 border-b border-slate-100 flex items-start justify-between bg-slate-50">
        <div>
          <div class="flex items-center gap-2 mb-1">
            <span id="modal-mode-badge" class="px-2 py-0.5 rounded text-[11px] font-semibold"></span>
            <span id="modal-date" class="text-xs text-slate-500"></span>
          </div>
          <h3 id="modal-title" class="text-base sm:text-lg font-bold text-slate-900 leading-snug"></h3>
        </div>
        <button onclick="closeModal()" class="text-slate-400 hover:text-slate-600 text-lg p-1.5 rounded-lg hover:bg-slate-200 transition">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <div class="p-5 overflow-y-auto custom-scrollbar space-y-4 text-xs text-slate-700">
        <!-- Info Grid -->
        <div class="grid grid-cols-2 gap-3 bg-slate-50 p-3 rounded-xl border border-slate-200">
          <div>
            <span class="text-slate-400 block mb-0.5 font-medium">授課講師</span>
            <span id="modal-lecturer" class="font-semibold text-slate-800 text-sm"></span>
          </div>
          <div>
            <span class="text-slate-400 block mb-0.5 font-medium">辦理單位</span>
            <span id="modal-unit" class="font-semibold text-slate-800 text-sm"></span>
          </div>
          <div class="col-span-2">
            <span class="text-slate-400 block mb-0.5 font-medium">研習地點</span>
            <span id="modal-location" class="text-slate-700"></span>
          </div>
          <div class="col-span-2" id="modal-meet-wrapper">
            <span class="text-slate-400 block mb-0.5 font-medium">線上會議連結 / 說明</span>
            <div id="modal-meet-content" class="text-blue-600 font-mono"></div>
          </div>
        </div>

        <!-- Outline / Schedule -->
        <div>
          <h4 class="font-bold text-slate-800 text-sm mb-1.5 flex items-center gap-1.5">
            <i class="fa-solid fa-book-open text-indigo-500"></i>
            研習大綱與課程說明
          </h4>
          <div id="modal-outline" class="whitespace-pre-wrap bg-slate-50 p-4 rounded-xl border border-slate-200 text-slate-600 leading-relaxed font-sans max-h-60 overflow-y-auto custom-scrollbar"></div>
        </div>
      </div>

      <div class="p-4 border-t border-slate-100 bg-slate-50 flex items-center justify-end gap-2.5">
        <button onclick="closeModal()" class="px-4 py-2 rounded-lg bg-slate-200 hover:bg-slate-300 text-slate-700 text-xs font-semibold transition">
          關閉
        </button>
        <a id="modal-reg-btn" href="#" target="_blank"
           class="px-5 py-2 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-semibold shadow-sm transition inline-flex items-center gap-1.5">
          <i class="fa-solid fa-arrow-up-right-from-square"></i>
          前往全教網報名
        </a>
      </div>
    </div>
  </div>

  <!-- Raw Data -->
  <script>
    const SEMINAR_DATA = {json_str};

    let currentTab = 'all';
    let filteredList = [...SEMINAR_DATA];

    function setTab(tab) {{
      currentTab = tab;
      
      // Update buttons
      document.querySelectorAll('.tab-btn').forEach(btn => {{
        btn.classList.remove('bg-indigo-600', 'text-white', 'shadow-sm');
        btn.classList.add('bg-slate-100', 'text-slate-700');
      }});
      const activeBtn = document.getElementById(`tab-${{tab}}`);
      if (activeBtn) {{
        activeBtn.classList.remove('bg-slate-100', 'text-slate-700');
        activeBtn.classList.add('bg-indigo-600', 'text-white', 'shadow-sm');
      }}

      handleSearch();
    }}

    function getTabDataset() {{
      if (currentTab === 'ai') {{
        return SEMINAR_DATA.filter(d => 
          (d['上述主題分類'] && d['上述主題分類'].includes('AI')) || 
          d['研習名稱'].toUpperCase().includes('AI') || 
          d['研習名稱'].includes('人工智慧')
        );
      }} else if (currentTab === 'online') {{
        return SEMINAR_DATA.filter(d => 
          d['線上/實體'] === '線上' || 
          d['線上/實體'] === '混成' || 
          (d['meet網址'] && d['meet網址'].trim().length > 0)
        );
      }} else if (currentTab === 'tech') {{
        return SEMINAR_DATA.filter(d => {{
          const c = d['上述主題分類'] || '';
          const n = d['研習名稱'] || '';
          return ['科技', '生活科技', '資訊科技'].some(k => c.includes(k)) ||
                 ['科技', '生活科技', '資訊科技', '資科', '生科'].some(k => n.includes(k));
        }});
      }}
      return SEMINAR_DATA;
    }}

    function handleSearch() {{
      const baseList = getTabDataset();
      const q = document.getElementById('search-input').value.trim().toLowerCase();
      const mode = document.getElementById('mode-filter').value;

      const clearBtn = document.getElementById('clear-search');
      if (q) {{
        clearBtn.classList.remove('hidden');
      }} else {{
        clearBtn.classList.add('hidden');
      }}

      filteredList = baseList.filter(d => {{
        // mode filter
        if (mode && d['線上/實體'] !== mode) return false;

        // search query
        if (q) {{
          const target = [
            d['研習名稱'],
            d['講師'],
            d['辦理單位'],
            d['研習地點'],
            d['研習大綱'],
            d['上述主題分類'],
            d['日期']
          ].filter(Boolean).join(' ').toLowerCase();
          if (!target.includes(q)) return false;
        }}
        return true;
      }});

      render();
    }}

    function clearSearch() {{
      document.getElementById('search-input').value = '';
      handleSearch();
    }}

    function resetFilters() {{
      document.getElementById('search-input').value = '';
      document.getElementById('mode-filter').value = '';
      setTab('all');
    }}

    function getModeBadge(mode) {{
      if (mode === '線上') {{
        return '<span class="inline-flex items-center gap-1 px-2 py-0.5 rounded text-[11px] font-semibold bg-emerald-100 text-emerald-800 border border-emerald-200"><i class="fa-solid fa-video text-[10px]"></i> 線上</span>';
      }} else if (mode === '混成') {{
        return '<span class="inline-flex items-center gap-1 px-2 py-0.5 rounded text-[11px] font-semibold bg-amber-100 text-amber-800 border border-amber-200"><i class="fa-solid fa-arrows-split-up-and-left text-[10px]"></i> 混成</span>';
      }}
      return '<span class="inline-flex items-center gap-1 px-2 py-0.5 rounded text-[11px] font-semibold bg-slate-100 text-slate-700 border border-slate-200"><i class="fa-solid fa-school text-[10px]"></i> 實體</span>';
    }}

    function getCategoryTags(catStr) {{
      if (!catStr) return '';
      const tags = catStr.split('、');
      return tags.map(t => {{
        let colorClass = 'bg-slate-100 text-slate-600 border-slate-200';
        if (t === 'AI') colorClass = 'bg-purple-100 text-purple-700 border-purple-200';
        else if (t === '科技') colorClass = 'bg-blue-100 text-blue-700 border-blue-200';
        else if (t === '資訊科技') colorClass = 'bg-sky-100 text-sky-700 border-sky-200';
        else if (t === '生活科技') colorClass = 'bg-amber-100 text-amber-700 border-amber-200';
        else if (t === 'gemini') colorClass = 'bg-teal-100 text-teal-700 border-teal-200';
        else if (t === 'canva') colorClass = 'bg-cyan-100 text-cyan-700 border-cyan-200';
        return `<span class="inline-block px-1.5 py-0.2 rounded text-[10px] font-medium border ${{colorClass}} mr-1 mb-1">${{t}}</span>`;
      }}).join('');
    }}

    function render() {{
      const tbody = document.getElementById('table-body');
      const cardsContainer = document.getElementById('cards-container');
      const emptyState = document.getElementById('empty-state');
      const counter = document.getElementById('filtered-count');

      counter.innerText = filteredList.length;

      if (filteredList.length === 0) {{
        tbody.innerHTML = '';
        cardsContainer.innerHTML = '';
        emptyState.classList.remove('hidden');
        return;
      }}

      emptyState.classList.add('hidden');

      // Desktop table
      let tableHtml = '';
      filteredList.forEach((d, idx) => {{
        const isOdd = idx % 2 === 0; // zebra striping
        const rowClass = isOdd ? 'zebra-odd' : 'bg-white';
        
        let meetBtn = '';
        if (d['meet網址']) {{
          if (d['meet網址'].startsWith('http') && !d['meet網址'].includes('\\n')) {{
            meetBtn = `<a href="${{d['meet網址']}}" target="_blank" title="進入 Meet 視訊" class="p-1.5 rounded-lg bg-emerald-50 text-emerald-600 hover:bg-emerald-100 transition inline-block"><i class="fa-solid fa-video"></i></a>`;
          }} else {{
            meetBtn = `<button onclick="openModal(${{d['序號']}})" title="${{d['meet網址']}}" class="p-1.5 rounded-lg bg-amber-50 text-amber-600 hover:bg-amber-100 transition inline-block"><i class="fa-solid fa-envelope"></i></button>`;
          }}
        }}

        tableHtml += `
          <tr class="${{rowClass}} transition">
            <td class="py-3 px-3 text-center text-slate-400 font-mono">${{idx + 1}}</td>
            <td class="py-3 px-3 text-slate-600 font-mono whitespace-nowrap">${{d['日期'].replace('至', '<br>至 ')}}</td>
            <td class="py-3 px-4">
              <a href="javascript:void(0)" onclick="openModal(${{d['序號']}})" class="font-semibold text-slate-900 hover:text-indigo-600 transition line-clamp-2">
                ${{d['研習名稱']}}
              </a>
              <div class="mt-1 flex items-center gap-2 text-[11px] text-slate-400">
                <span><i class="fa-solid fa-location-dot mr-1 text-slate-300"></i>${{d['研習地點'] || '線上教室'}}</span>
              </div>
            </td>
            <td class="py-3 px-3 text-center whitespace-nowrap">${{getModeBadge(d['線上/實體'])}}</td>
            <td class="py-3 px-3">${{getCategoryTags(d['上述主題分類'])}}</td>
            <td class="py-3 px-3 font-medium text-slate-800">${{d['講師'] || '<span class="text-slate-300">-</span>'}}</td>
            <td class="py-3 px-3 text-slate-600 text-[11px]">${{d['辦理單位'] || '<span class="text-slate-300">-</span>'}}</td>
            <td class="py-3 px-3 text-center whitespace-nowrap">
              <div class="inline-flex items-center gap-1.5">
                ${{meetBtn}}
                <button onclick="openModal(${{d['序號']}})" title="查看大綱細節" class="p-1.5 rounded-lg bg-indigo-50 text-indigo-600 hover:bg-indigo-100 transition">
                  <i class="fa-solid fa-file-lines"></i>
                </button>
                <a href="${{d['研習報名網址']}}" target="_blank" title="前往全教網報名" class="p-1.5 rounded-lg bg-blue-600 hover:bg-blue-500 text-white transition shadow-sm">
                  <i class="fa-solid fa-arrow-up-right-from-square"></i>
                </a>
              </div>
            </td>
          </tr>
        `;
      }});
      tbody.innerHTML = tableHtml;

      // Mobile cards
      let cardsHtml = '';
      filteredList.forEach((d, idx) => {{
        cardsHtml += `
          <div class="bg-white p-4 rounded-xl shadow-sm border border-slate-200 space-y-2.5">
            <div class="flex items-start justify-between gap-2">
              <div class="flex items-center gap-1.5">
                <span class="text-xs font-mono text-slate-400">#${{idx + 1}}</span>
                ${{getModeBadge(d['線上/實體'])}}
              </div>
              <span class="text-[11px] font-mono text-slate-500 bg-slate-100 px-2 py-0.5 rounded">${{d['日期'].split('至')[0]}}</span>
            </div>
            
            <h4 class="font-bold text-slate-900 text-sm leading-snug cursor-pointer hover:text-indigo-600" onclick="openModal(${{d['序號']}})">
              ${{d['研習名稱']}}
            </h4>

            <div class="flex flex-wrap gap-1">
              ${{getCategoryTags(d['上述主題分類'])}}
            </div>

            <div class="text-xs text-slate-600 space-y-1 bg-slate-50 p-2.5 rounded-lg">
              <div><strong class="text-slate-400 font-medium">講師：</strong>${{d['講師'] || '無'}}</div>
              <div><strong class="text-slate-400 font-medium">單位：</strong>${{d['辦理單位']}}</div>
              <div><strong class="text-slate-400 font-medium">地點：</strong>${{d['研習地點'] || '線上教室'}}</div>
            </div>

            <div class="flex items-center justify-between pt-1">
              <button onclick="openModal(${{d['序號']}})" class="text-xs font-medium text-indigo-600 hover:text-indigo-800">
                <i class="fa-solid fa-circle-info mr-1"></i>查看大綱
              </button>
              <a href="${{d['研習報名網址']}}" target="_blank"
                 class="px-3.5 py-1.5 rounded-lg bg-indigo-600 text-white text-xs font-semibold shadow-sm inline-flex items-center gap-1.5">
                <span>報名</span>
                <i class="fa-solid fa-arrow-up-right-from-square text-[10px]"></i>
              </a>
            </div>
          </div>
        `;
      }});
      cardsContainer.innerHTML = cardsHtml;
    }}

    function openModal(id) {{
      const item = SEMINAR_DATA.find(d => d['序號'] === id);
      if (!item) return;

      document.getElementById('modal-title').innerText = item['研習名稱'];
      document.getElementById('modal-date').innerText = item['日期'];
      document.getElementById('modal-lecturer').innerText = item['講師'] || '未註明';
      document.getElementById('modal-unit').innerText = item['辦理單位'] || '未註明';
      document.getElementById('modal-location').innerText = item['研習地點'] || '線上教室';
      document.getElementById('modal-outline').innerText = item['研習大綱'] || '無詳細簡介與課程表';
      document.getElementById('modal-reg-btn').href = item['研習報名網址'];

      // Mode Badge
      document.getElementById('modal-mode-badge').innerHTML = getModeBadge(item['線上/實體']);

      // Meet wrapper
      const meetWrapper = document.getElementById('modal-meet-wrapper');
      const meetContent = document.getElementById('modal-meet-content');
      if (item['meet網址']) {{
        meetWrapper.classList.remove('hidden');
        if (item['meet網址'].startsWith('http') && !item['meet網址'].includes('\\n')) {{
          meetContent.innerHTML = `<a href="${{item['meet網址']}}" target="_blank" class="underline hover:text-blue-800 break-all"><i class="fa-solid fa-video mr-1"></i>${{item['meet網址']}}</a>`;
        }} else {{
          meetContent.innerText = item['meet網址'];
        }}
      }} else {{
        meetWrapper.classList.add('hidden');
      }}

      document.getElementById('detail-modal').classList.remove('hidden');
    }}

    function closeModal() {{
      document.getElementById('detail-modal').classList.add('hidden');
    }}

    // Close modal on Escape
    window.addEventListener('keydown', e => {{
      if (e.key === 'Escape') closeModal();
    }});

    // Initialize
    render();
  </script>
</body>
</html>
'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_template)

print('Generated index.html successfully!')

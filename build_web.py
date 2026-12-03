import json

with open('seminars.json', 'r', encoding='utf-8') as f:
    seminars = json.load(f)

json_str = json.dumps(seminars, ensure_ascii=False)

html_template = f'''<!DOCTYPE html>
<html lang="zh-TW">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>全國教師在職進修研習導覽系統 (115/11/30 ~ 115/12/06)</title>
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
    .card-fav-active {{
      border-color: #f43f5e !important;
      box-shadow: 0 4px 14px -2px rgba(244, 63, 94, 0.18);
    }}
  </style>
</head>
<body class="min-h-screen text-slate-800 flex flex-col">

  <!-- Header Banner -->
  <header class="bg-gradient-to-r from-slate-900 via-indigo-950 to-blue-900 text-white shadow-lg sticky top-0 z-30">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4 sm:py-5">
      <div class="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
        <div>
          <div class="flex items-center gap-2 mb-1 flex-wrap">
            <span class="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-blue-500/20 text-blue-300 border border-blue-400/30">
              115學年度教師進修
            </span>
            <span class="text-xs text-slate-300">
              <i class="fa-regular fa-calendar mr-1"></i>115/11/30 ~ 116/01/03
            </span>
            <span id="today-indicator" class="text-xs px-2.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 border border-emerald-400/30 font-medium">
              <i class="fa-solid fa-clock mr-1"></i>今日載入中...
            </span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold tracking-tight text-white flex items-center gap-2.5">
            <i class="fa-solid fa-graduation-cap text-indigo-400"></i>
            全國教師研習檢索與行事曆導覽
          </h1>
          <p class="text-xs sm:text-sm text-slate-300 mt-1">
            涵蓋 AI・Canva・Gemini・影音・科技領域・生活科技・資訊科技研習彙整
          </p>
        </div>

        <!-- Quick Links -->
        <div class="flex flex-wrap items-center gap-2">
          <a href="全國教師在職進修研習_1151130_1160103_總表.xlsx" download
             class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-medium shadow-sm transition">
            <i class="fa-solid fa-file-excel"></i>
            下載總表 Excel
          </a>
          <a href="https://github.com/yaoshuchin/inservice-ai-tech-1151130" target="_blank"
             class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 text-xs font-medium transition">
            <i class="fa-brands fa-github"></i>
            GitHub
          </a>
          <a href="https://drive.google.com/drive/folders/1ou_AvKgMuXrRSIFRyA0QD0lwtScBkYPz" target="_blank"
             class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-medium shadow-sm transition">
            <i class="fa-brands fa-google-drive"></i>
            雲端硬碟
          </a>
        </div>
      </div>
    </div>
  </header>

  <!-- Main Container -->
  <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-5 flex-1 w-full">

    <!-- KPI Stats Cards -->
    <div class="grid grid-cols-2 lg:grid-cols-5 gap-3 mb-5">
      <!-- Total -->
      <div onclick="setCategory('all'); resetSubFilters();" class="cursor-pointer bg-white p-3.5 rounded-xl shadow-sm border border-slate-200 hover:border-indigo-400 transition group">
        <div class="flex items-center justify-between">
          <span class="text-xs font-medium text-slate-500">全部研習</span>
          <span class="w-7 h-7 rounded-lg bg-indigo-50 text-indigo-600 flex items-center justify-center text-xs group-hover:scale-110 transition">
            <i class="fa-solid fa-list-check"></i>
          </span>
        </div>
        <div class="text-xl sm:text-2xl font-bold text-slate-900 mt-1" id="kpi-all">240</div>
        <div class="text-[10px] text-slate-400">完整活動檔期</div>
      </div>

      <!-- Today -->
      <div onclick="toggleTodayFilter()" class="cursor-pointer bg-white p-3.5 rounded-xl shadow-sm border border-slate-200 hover:border-amber-400 transition group">
        <div class="flex items-center justify-between">
          <span class="text-xs font-medium text-slate-500">今日研習</span>
          <span class="w-7 h-7 rounded-lg bg-amber-50 text-amber-600 flex items-center justify-center text-xs group-hover:scale-110 transition">
            <i class="fa-solid fa-calendar-day"></i>
          </span>
        </div>
        <div class="text-xl sm:text-2xl font-bold text-amber-600 mt-1" id="kpi-today">0</div>
        <div class="text-[10px] text-slate-400">點擊僅看今日</div>
      </div>

      <!-- Favorite -->
      <div onclick="toggleFavoriteFilter()" class="cursor-pointer bg-white p-3.5 rounded-xl shadow-sm border border-slate-200 hover:border-rose-400 transition group">
        <div class="flex items-center justify-between">
          <span class="text-xs font-medium text-slate-500">我的最愛</span>
          <span class="w-7 h-7 rounded-lg bg-rose-50 text-rose-500 flex items-center justify-center text-xs group-hover:scale-110 transition">
            <i class="fa-solid fa-heart"></i>
          </span>
        </div>
        <div class="text-xl sm:text-2xl font-bold text-rose-600 mt-1" id="kpi-fav">0</div>
        <div class="text-[10px] text-slate-400">點擊查看收藏</div>
      </div>

      <!-- AI -->
      <div onclick="setCategory('ai')" class="cursor-pointer bg-white p-3.5 rounded-xl shadow-sm border border-slate-200 hover:border-purple-400 transition group">
        <div class="flex items-center justify-between">
          <span class="text-xs font-medium text-slate-500">AI / 生成式</span>
          <span class="w-7 h-7 rounded-lg bg-purple-50 text-purple-600 flex items-center justify-center text-xs group-hover:scale-110 transition">
            <i class="fa-solid fa-robot"></i>
          </span>
        </div>
        <div class="text-xl sm:text-2xl font-bold text-purple-700 mt-1" id="kpi-ai">143</div>
        <div class="text-[10px] text-slate-400">GenAI / 提示詞</div>
      </div>

      <!-- Tech -->
      <div onclick="setCategory('tech')" class="cursor-pointer bg-white p-3.5 rounded-xl shadow-sm border border-slate-200 hover:border-sky-400 transition group col-span-2 lg:col-span-1">
        <div class="flex items-center justify-between">
          <span class="text-xs font-medium text-slate-500">科技 / 生科 / 資科</span>
          <span class="w-7 h-7 rounded-lg bg-sky-50 text-sky-600 flex items-center justify-center text-xs group-hover:scale-110 transition">
            <i class="fa-solid fa-microchip"></i>
          </span>
        </div>
        <div class="text-xl sm:text-2xl font-bold text-sky-700 mt-1" id="kpi-tech">128</div>
        <div class="text-[10px] text-slate-400">科技領域專題</div>
      </div>
    </div>

    <!-- Navigation Tabs & View Mode Switcher -->
    <div class="bg-white rounded-xl shadow-sm border border-slate-200 p-4 mb-5">
      
      <!-- Top Row: Category Tabs + View Switcher (Cards / List) -->
      <div class="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-3 border-b border-slate-100 pb-3 mb-3">
        <!-- 4 Categories requested -->
        <div class="flex flex-wrap items-center gap-2">
          <!-- Category 1: 全部研習 -->
          <button id="cat-all" onclick="setCategory('all')"
                  class="cat-btn px-4 py-2 rounded-lg text-xs font-bold bg-indigo-600 text-white transition flex items-center gap-1.5 shadow-sm">
            <i class="fa-solid fa-layer-group"></i>
            <span>全部研習</span>
            <span class="bg-indigo-700 text-white text-[10px] px-1.5 py-0.2 rounded-full" id="badge-all">240</span>
          </button>

          <!-- Category 2: AI 專區 -->
          <button id="cat-ai" onclick="setCategory('ai')"
                  class="cat-btn px-4 py-2 rounded-lg text-xs font-semibold bg-slate-100 text-slate-700 hover:bg-slate-200 transition flex items-center gap-1.5">
            <i class="fa-solid fa-microchip-ai text-purple-600"></i>
            <span>AI 專區</span>
            <span class="bg-slate-200 text-slate-700 text-[10px] px-1.5 py-0.2 rounded-full" id="badge-ai">143</span>
          </button>

          <!-- Category 3: 線上研習 -->
          <button id="cat-online" onclick="setCategory('online')"
                  class="cat-btn px-4 py-2 rounded-lg text-xs font-semibold bg-slate-100 text-slate-700 hover:bg-slate-200 transition flex items-center gap-1.5">
            <i class="fa-solid fa-headset text-emerald-600"></i>
            <span>線上研習</span>
            <span class="bg-slate-200 text-slate-700 text-[10px] px-1.5 py-0.2 rounded-full" id="badge-online">42</span>
          </button>

          <!-- Category 4: 科技、生活科技、資訊科技 -->
          <button id="cat-tech" onclick="setCategory('tech')"
                  class="cat-btn px-4 py-2 rounded-lg text-xs font-semibold bg-slate-100 text-slate-700 hover:bg-slate-200 transition flex items-center gap-1.5">
            <i class="fa-solid fa-screwdriver-wrench text-sky-600"></i>
            <span>科技、生科、資科</span>
            <span class="bg-slate-200 text-slate-700 text-[10px] px-1.5 py-0.2 rounded-full" id="badge-tech">128</span>
          </button>

          <!-- Category 5: 媒體素養講座 (含YouTube直播) -->
          <button id="cat-media" onclick="setCategory('media')"
                  class="cat-btn px-4 py-2 rounded-lg text-xs font-semibold bg-slate-100 text-slate-700 hover:bg-slate-200 transition flex items-center gap-1.5">
            <i class="fa-brands fa-youtube text-rose-600"></i>
            <span>媒體素養講座</span>
            <span class="bg-slate-200 text-slate-700 text-[10px] px-1.5 py-0.2 rounded-full" id="badge-media">16</span>
          </button>

          <!-- Category 6: AI線上研習 (有實際meet/直播網址) -->
          <button id="cat-ai-online" onclick="setCategory('ai-online')"
                  class="cat-btn px-4 py-2 rounded-lg text-xs font-semibold bg-slate-100 text-slate-700 hover:bg-slate-200 transition flex items-center gap-1.5">
            <i class="fa-solid fa-video text-emerald-600"></i>
            <span>AI線上研習</span>
            <span class="bg-slate-200 text-slate-700 text-[10px] px-1.5 py-0.2 rounded-full" id="badge-ai-online">0</span>
          </button>

          <!-- Category 7: mail通知 (待通知/Mail寄發網址) -->
          <button id="cat-mail" onclick="setCategory('mail')"
                  class="cat-btn px-4 py-2 rounded-lg text-xs font-semibold bg-slate-100 text-slate-700 hover:bg-slate-200 transition flex items-center gap-1.5">
            <i class="fa-solid fa-envelope text-amber-600"></i>
            <span>mail通知</span>
            <span class="bg-slate-200 text-slate-700 text-[10px] px-1.5 py-0.2 rounded-full" id="badge-mail">0</span>
          </button>
        </div>

        <!-- RIGHT: View Mode Switcher (Card vs List) + Quick Filter Toggles -->
        <div class="flex items-center gap-2.5 flex-wrap">
          <!-- View Mode Switcher Segmented Control -->
          <div class="bg-slate-100 p-1 rounded-xl flex items-center border border-slate-200">
            <!-- Cards Mode Button -->
            <button id="btn-mode-cards" onclick="setViewMode('cards')"
                    class="px-3.5 py-1.5 rounded-lg text-xs font-bold transition flex items-center gap-1.5 bg-white text-indigo-600 shadow-sm">
              <i class="fa-solid fa-id-card"></i>
              <span>卡片式</span>
            </button>
            <!-- List / Table Mode Button -->
            <button id="btn-mode-list" onclick="setViewMode('list')"
                    class="px-3.5 py-1.5 rounded-lg text-xs font-semibold transition flex items-center gap-1.5 text-slate-600 hover:text-slate-900">
              <i class="fa-solid fa-list-ul"></i>
              <span>條列式</span>
            </button>
          </div>

          <div class="h-5 w-px bg-slate-200 hidden sm:block"></div>

          <!-- Toggle Today Button -->
          <button id="btn-today-toggle" onclick="toggleTodayFilter()"
                  class="px-3 py-1.5 rounded-lg text-xs font-semibold border border-amber-300 bg-amber-50 text-amber-800 hover:bg-amber-100 transition flex items-center gap-1.5">
            <i class="fa-solid fa-calendar-day text-amber-600"></i>
            <span>今日研習</span>
            <span id="sub-badge-today" class="bg-amber-200 text-amber-900 text-[10px] px-1.5 rounded-full">0</span>
          </button>

          <!-- Toggle Favorite Button -->
          <button id="btn-fav-toggle" onclick="toggleFavoriteFilter()"
                  class="px-3 py-1.5 rounded-lg text-xs font-semibold border border-rose-300 bg-rose-50 text-rose-800 hover:bg-rose-100 transition flex items-center gap-1.5">
            <i class="fa-solid fa-heart text-rose-500"></i>
            <span>我的最愛</span>
            <span id="sub-badge-fav" class="bg-rose-200 text-rose-900 text-[10px] px-1.5 rounded-full">0</span>
          </button>
        </div>
      </div>

      <!-- Second Row: Search & Sub-Filters -->
      <div class="flex flex-col sm:flex-row items-center gap-3">
        <!-- Search Input -->
        <div class="relative flex-1 w-full">
          <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none text-slate-400">
            <i class="fa-solid fa-magnifying-glass text-xs"></i>
          </div>
          <input type="text" id="search-input" oninput="handleSearch()"
                 placeholder="搜尋研習名稱、講師姓名、辦理單位、地點、大綱關鍵字..."
                 class="w-full pl-9 pr-8 py-2 rounded-lg border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent bg-slate-50 hover:bg-white transition" />
          <button id="clear-search" onclick="clearSearch()" class="hidden absolute inset-y-0 right-0 pr-3 flex items-center text-slate-400 hover:text-slate-600">
            <i class="fa-solid fa-circle-xmark text-xs"></i>
          </button>
        </div>

        <!-- Mode Filter, Week Group & Date Range -->
        <div class="w-full sm:w-auto flex flex-wrap items-center gap-2">
          <!-- Weekly Group Dropdown (每7天週一到週日為一組) -->
          <select id="week-filter" onchange="handleSearch()" title="依每週（週一至週日）分組篩選"
                  class="w-full sm:w-auto px-3 py-2 rounded-lg border border-indigo-200 text-xs font-semibold text-indigo-800 bg-indigo-50/70 focus:outline-none focus:ring-2 focus:ring-indigo-500">
            <option value="">全部週次（週一～週日）</option>
          </select>

          <select id="mode-filter" onchange="handleSearch()"
                  class="w-full sm:w-auto px-3 py-2 rounded-lg border border-slate-200 text-xs font-medium text-slate-700 bg-slate-50 focus:outline-none focus:ring-2 focus:ring-indigo-500">
            <option value="">全部授課形式</option>
            <option value="線上">僅看線上</option>
            <option value="實體">僅看實體</option>
            <option value="混成">僅看混成</option>
          </select>

          <!-- Date Range Search (日期區間檢索) -->
          <div class="flex items-center gap-1.5 bg-slate-50 border border-slate-200 rounded-lg px-2.5 py-1">
            <i class="fa-regular fa-calendar text-slate-400 text-xs"></i>
            <input type="date" id="date-start" onchange="handleSearch()" title="起始日期"
                   class="bg-transparent text-xs font-medium text-slate-700 focus:outline-none w-[112px]" />
            <span class="text-slate-400 text-xs">~</span>
            <input type="date" id="date-end" onchange="handleSearch()" title="結束日期"
                   class="bg-transparent text-xs font-medium text-slate-700 focus:outline-none w-[112px]" />
            <button id="clear-date-btn" onclick="clearDateRange()" title="清除日期"
                    class="hidden text-slate-400 hover:text-rose-500 transition ml-0.5">
              <i class="fa-solid fa-circle-xmark text-xs"></i>
            </button>
          </div>

          <!-- Result Counter -->
          <div class="text-xs text-slate-500 whitespace-nowrap px-1">
            共 <span id="filtered-count" class="font-bold text-indigo-600">256</span> 筆
          </div>
        </div>
      </div>
    </div>

    <!-- Active Filter Notice (if today or fav active) -->
    <div id="filter-notice" class="hidden mb-4 p-3 rounded-xl bg-indigo-50 border border-indigo-200 flex items-center justify-between text-xs text-indigo-800">
      <div class="flex items-center gap-2">
        <i class="fa-solid fa-filter text-indigo-500"></i>
        <span id="filter-notice-text">目前啟用了特別篩選</span>
      </div>
      <button onclick="resetSubFilters()" class="text-indigo-600 hover:text-indigo-900 font-semibold underline">
        清除特殊篩選
      </button>
    </div>

    <!-- PRESENTATION CONTAINER 1: Cards View (卡片式) -->
    <div id="container-cards" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      <!-- Dynamically Rendered Cards -->
    </div>

    <!-- PRESENTATION CONTAINER 2: List / Table View (條列式) -->
    <div id="container-list" class="bg-white rounded-xl shadow-sm border border-slate-200 overflow-hidden hidden">
      <div class="overflow-x-auto max-h-[720px] custom-scrollbar">
        <table class="w-full text-left border-collapse text-xs">
          <thead class="bg-slate-900 text-white sticky top-0 z-10 shadow-sm">
            <tr>
              <th class="py-3 px-2.5 font-semibold text-center w-10">最愛</th>
              <th class="py-3 px-2 font-semibold text-center w-10">序</th>
              <th class="py-3 px-3 font-semibold w-28">日期</th>
              <th class="py-3 px-4 font-semibold min-w-[220px]">研習名稱</th>
              <th class="py-3 px-2 font-semibold w-20 text-center">形式</th>
              <th class="py-3 px-3 font-semibold min-w-[130px]">分類標籤</th>
              <th class="py-3 px-3 font-semibold w-24">講師</th>
              <th class="py-3 px-3 font-semibold min-w-[150px]">辦理單位</th>
              <th class="py-3 px-3 font-semibold text-center w-36">功能操作</th>
            </tr>
          </thead>
          <tbody id="table-body" class="divide-y divide-slate-200 text-slate-700">
            <!-- Dynamically Rendered Rows -->
          </tbody>
        </table>
      </div>
    </div>

    <!-- Empty State -->
    <div id="empty-state" class="hidden text-center py-16 bg-white rounded-xl border border-slate-200 my-4">
      <div class="w-16 h-16 bg-slate-100 rounded-full flex items-center justify-center mx-auto text-slate-400 text-2xl mb-3">
        <i class="fa-solid fa-inbox"></i>
      </div>
      <h3 class="text-base font-semibold text-slate-700">沒有符合條件的研習活動</h3>
      <p class="text-xs text-slate-400 mt-1">請嘗試調整搜尋關鍵字，或取消「今日研習 / 我的最愛」篩選</p>
      <button onclick="resetAll()" class="mt-4 px-4 py-2 rounded-lg bg-indigo-50 text-indigo-600 hover:bg-indigo-100 text-xs font-semibold transition">
        重設所有條件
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
          <div class="flex items-center gap-2 mb-1 flex-wrap">
            <span id="modal-mode-badge" class="px-2 py-0.5 rounded text-[11px] font-semibold"></span>
            <span id="modal-date" class="text-xs text-slate-500"></span>
            <span id="modal-today-badge" class="hidden px-2 py-0.5 rounded text-[10px] font-bold bg-amber-100 text-amber-800 border border-amber-200">
              <i class="fa-solid fa-calendar-day mr-1"></i>今日開課
            </span>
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
            <div id="modal-meet-content" class="text-blue-600 font-mono break-all"></div>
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

      <div class="p-4 border-t border-slate-100 bg-slate-50 flex items-center justify-between gap-2">
        <button id="modal-cal-btn" onclick=""
                class="px-3.5 py-2 rounded-lg bg-amber-500 hover:bg-amber-600 text-white text-xs font-semibold shadow-sm transition inline-flex items-center gap-1.5">
          <i class="fa-solid fa-calendar-plus"></i>
          加入行事曆
        </button>

        <div class="flex items-center gap-2">
          <button onclick="closeModal()" class="px-3.5 py-2 rounded-lg bg-slate-200 hover:bg-slate-300 text-slate-700 text-xs font-semibold transition">
            關閉
          </button>
          <a id="modal-reg-btn" href="#" target="_blank"
             class="px-4 py-2 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-semibold shadow-sm transition inline-flex items-center gap-1.5">
            <i class="fa-solid fa-arrow-up-right-from-square"></i>
            全教網報名
          </a>
        </div>
      </div>
    </div>
  </div>

  <!-- Javascript Logic -->
  <script>
    const SEMINAR_DATA = {json_str};

    // Dynamically compute Today's date from browser local time
    function getTodayInfo() {{
      const now = new Date();
      const y = now.getFullYear();
      const m = now.getMonth() + 1;
      const d = now.getDate();
      const rocYear = y - 1911;
      return {{
        y, m, d,
        rocStr: `${{rocYear}}/${{m}}/${{d}}`,
        rocPadStr: `${{rocYear}}/${{String(m).padStart(2, '0')}}/${{String(d).padStart(2, '0')}}`,
        numVal: y * 10000 + m * 100 + d
      }};
    }}

    const TODAY_INFO = getTodayInfo();

    // Update header today indicator immediately
    const todayIndicatorEl = document.getElementById('today-indicator');
    if (todayIndicatorEl) {{
      todayIndicatorEl.innerHTML = `<i class="fa-solid fa-clock mr-1"></i>今日：${{TODAY_INFO.rocPadStr}}`;
    }}

    // Local Storage for Favorites
    let favorites = [];
    try {{
      const saved = localStorage.getItem('teacher_seminar_favorites');
      if (saved) favorites = JSON.parse(saved);
    }} catch (e) {{
      favorites = [];
    }}

    // State Variables
    let currentCategory = 'all'; // 'all', 'ai', 'online', 'tech'
    let currentViewMode = 'cards'; // 'cards' (卡片式) or 'list' (條列式)
    let onlyToday = false;
    let onlyFav = false;
    let filteredList = [...SEMINAR_DATA];

    function parseDateNums(dateStr) {{
      if (!dateStr) return [];
      const matches = [...dateStr.matchAll(/(\\d{{4}})[\\/\\-](\\d{{1,2}})[\\/\\-](\\d{{1,2}})/g)];
      return matches.map(m => parseInt(m[1], 10) * 10000 + parseInt(m[2], 10) * 100 + parseInt(m[3], 10));
    }}

    function isSeminarToday(d) {{
      const nums = parseDateNums(d['日期']);
      if (nums.length >= 2) {{
        return TODAY_INFO.numVal >= nums[0] && TODAY_INFO.numVal <= nums[1];
      }} else if (nums.length === 1) {{
        return TODAY_INFO.numVal === nums[0];
      }}
      return false;
    }}

    function isSeminarFavorited(id) {{
      return favorites.includes(id);
    }}

    function toggleFavorite(id, event) {{
      if (event) event.stopPropagation();
      const idx = favorites.indexOf(id);
      if (idx > -1) {{
        favorites.splice(idx, 1);
      }} else {{
        favorites.push(id);
      }}
      try {{
        localStorage.setItem('teacher_seminar_favorites', JSON.stringify(favorites));
      }} catch (e) {{}}
      
      updateKpis();
      handleSearch();
    }}

    function toggleTodayFilter() {{
      onlyToday = !onlyToday;
      if (onlyToday) onlyFav = false;
      updateFilterNotice();
      handleSearch();
    }}

    function toggleFavoriteFilter() {{
      onlyFav = !onlyFav;
      if (onlyFav) onlyToday = false;
      updateFilterNotice();
      handleSearch();
    }}

    function resetSubFilters() {{
      onlyToday = false;
      onlyFav = false;
      updateFilterNotice();
      handleSearch();
    }}

    function resetAll() {{
      document.getElementById('search-input').value = '';
      document.getElementById('mode-filter').value = '';
      document.getElementById('week-filter').value = '';
      document.getElementById('date-start').value = '';
      document.getElementById('date-end').value = '';
      onlyToday = false;
      onlyFav = false;
      setCategory('all');
    }}

    function clearDateRange() {{
      document.getElementById('date-start').value = '';
      document.getElementById('date-end').value = '';
      handleSearch();
    }}

    function updateFilterNotice() {{
      const notice = document.getElementById('filter-notice');
      const text = document.getElementById('filter-notice-text');
      const btnToday = document.getElementById('btn-today-toggle');
      const btnFav = document.getElementById('btn-fav-toggle');

      if (onlyToday) {{
        notice.classList.remove('hidden');
        text.innerHTML = `<span class="font-bold text-amber-700">正在篩選：📅 僅顯示今日 (${{TODAY_INFO.rocPadStr}}) 研習活動</span>`;
        btnToday.classList.add('bg-amber-500', 'text-white', 'border-amber-600');
        btnToday.classList.remove('bg-amber-50', 'text-amber-800');
      }} else {{
        btnToday.classList.remove('bg-amber-500', 'text-white', 'border-amber-600');
        btnToday.classList.add('bg-amber-50', 'text-amber-800');
      }}

      if (onlyFav) {{
        notice.classList.remove('hidden');
        text.innerHTML = '<span class="font-bold text-rose-700">正在篩選：💖 僅顯示我的最愛收藏研習</span>';
        btnFav.classList.add('bg-rose-500', 'text-white', 'border-rose-600');
        btnFav.classList.remove('bg-rose-50', 'text-rose-800');
      }} else {{
        btnFav.classList.remove('bg-rose-500', 'text-white', 'border-rose-600');
        btnFav.classList.add('bg-rose-50', 'text-rose-800');
      }}

      if (!onlyToday && !onlyFav) {{
        notice.classList.add('hidden');
      }}
    }}

    function updateKpis() {{
      document.getElementById('kpi-fav').innerText = favorites.length;
      document.getElementById('sub-badge-fav').innerText = favorites.length;

      const todayCount = SEMINAR_DATA.filter(isSeminarToday).length;
      document.getElementById('kpi-today').innerText = todayCount;
      document.getElementById('sub-badge-today').innerText = todayCount;

      const allCount = SEMINAR_DATA.length;
      const aiCount = SEMINAR_DATA.filter(d => (d['上述主題分類'] && d['上述主題分類'].includes('AI')) || d['研習名稱'].toUpperCase().includes('AI') || d['研習名稱'].includes('人工智慧')).length;
      const onlineCount = SEMINAR_DATA.filter(d => d['線上/實體'] === '線上' || d['線上/實體'] === '混成' || (d['meet網址'] && d['meet網址'].trim().length > 0)).length;
      const techCount = SEMINAR_DATA.filter(d => {{
        const c = d['上述主題分類'] || '';
        const n = d['研習名稱'] || '';
        return ['科技', '生活科技', '資訊科技'].some(k => c.includes(k)) || ['科技', '生活科技', '資訊科技', '資科', '生科'].some(k => n.includes(k));
      }}).length;
      const mediaCount = SEMINAR_DATA.filter(d => d['來源'] === '媒體素養講座' || (d['上述主題分類'] && d['上述主題分類'].includes('媒體素養'))).length;
      const aiOnlineCount = SEMINAR_DATA.filter(d => isAiItem(d) && hasActualMeetUrl(d)).length;
      const mailCount = SEMINAR_DATA.filter(d => isAiItem(d) && (d['meet網址'] || '').trim() && !hasActualMeetUrl(d)).length;

      document.getElementById('kpi-all').innerText = allCount;
      document.getElementById('badge-all').innerText = allCount;
      document.getElementById('kpi-ai').innerText = aiCount;
      document.getElementById('badge-ai').innerText = aiCount;
      document.getElementById('badge-online').innerText = onlineCount;
      document.getElementById('kpi-tech').innerText = techCount;
      document.getElementById('badge-tech').innerText = techCount;
      const badgeMedia = document.getElementById('badge-media');
      if (badgeMedia) badgeMedia.innerText = mediaCount;
      const badgeAiOnline = document.getElementById('badge-ai-online');
      if (badgeAiOnline) badgeAiOnline.innerText = aiOnlineCount;
      const badgeMail = document.getElementById('badge-mail');
      if (badgeMail) badgeMail.innerText = mailCount;
    }}

    function isAiItem(d) {{
      return (d['上述主題分類'] && d['上述主題分類'].includes('AI')) ||
             (d['研習名稱'] || '').toUpperCase().includes('AI') ||
             (d['研習名稱'] || '').includes('人工智慧');
    }}

    function hasActualMeetUrl(d) {{
      const m = (d['meet網址'] || '').trim();
      return m.includes('http://') || m.includes('https://');
    }}

    // Switch Category Tab (全部 / AI / 線上 / 科技)
    function setCategory(cat) {{
      currentCategory = cat;
      
      // Update Category Buttons
      document.querySelectorAll('.cat-btn').forEach(btn => {{
        btn.classList.remove('bg-indigo-600', 'text-white', 'shadow-sm');
        btn.classList.add('bg-slate-100', 'text-slate-700');
      }});

      const activeBtn = document.getElementById(`cat-${{cat}}`);
      if (activeBtn) {{
        activeBtn.classList.remove('bg-slate-100', 'text-slate-700');
        activeBtn.classList.add('bg-indigo-600', 'text-white', 'shadow-sm');
      }}

      handleSearch();
    }}

    // Switch View Mode (卡片式 / 條列式)
    function setViewMode(mode) {{
      currentViewMode = mode;

      const btnCards = document.getElementById('btn-mode-cards');
      const btnList = document.getElementById('btn-mode-list');

      if (mode === 'cards') {{
        btnCards.classList.add('bg-white', 'text-indigo-600', 'shadow-sm', 'font-bold');
        btnCards.classList.remove('text-slate-600');
        btnList.classList.remove('bg-white', 'text-indigo-600', 'shadow-sm', 'font-bold');
        btnList.classList.add('text-slate-600');
      }} else {{
        btnList.classList.add('bg-white', 'text-indigo-600', 'shadow-sm', 'font-bold');
        btnList.classList.remove('text-slate-600');
        btnCards.classList.remove('bg-white', 'text-indigo-600', 'shadow-sm', 'font-bold');
        btnCards.classList.add('text-slate-600');
      }}

      render();
    }}

    function getCategoryDataset() {{
      if (currentCategory === 'ai') {{
        return SEMINAR_DATA.filter(d => 
          (d['上述主題分類'] && d['上述主題分類'].includes('AI')) || 
          d['研習名稱'].toUpperCase().includes('AI') || 
          d['研習名稱'].includes('人工智慧')
        );
      }} else if (currentCategory === 'online') {{
        return SEMINAR_DATA.filter(d => 
          d['線上/實體'] === '線上' || 
          d['線上/實體'] === '混成' || 
          (d['meet網址'] && d['meet網址'].trim().length > 0)
        );
      }} else if (currentCategory === 'tech') {{
        return SEMINAR_DATA.filter(d => {{
          const c = d['上述主題分類'] || '';
          const n = d['研習名稱'] || '';
          return ['科技', '生活科技', '資訊科技'].some(k => c.includes(k)) ||
                 ['科技', '生活科技', '資訊科技', '資科', '生科'].some(k => n.includes(k));
        }});
      }} else if (currentCategory === 'media') {{
        return SEMINAR_DATA.filter(d => d['來源'] === '媒體素養講座' || (d['上述主題分類'] && d['上述主題分類'].includes('媒體素養')));
      }} else if (currentCategory === 'ai-online') {{
        return SEMINAR_DATA.filter(d => isAiItem(d) && hasActualMeetUrl(d));
      }} else if (currentCategory === 'mail') {{
        return SEMINAR_DATA.filter(d => isAiItem(d) && (d['meet網址'] || '').trim() && !hasActualMeetUrl(d));
      }}
      return SEMINAR_DATA;
    }}

    function handleSearch() {{
      const baseList = getCategoryDataset();
      const q = document.getElementById('search-input').value.trim().toLowerCase();
      const mode = document.getElementById('mode-filter').value;
      const weekRange = document.getElementById('week-filter').value;
      const dateStart = document.getElementById('date-start').value;
      const dateEnd = document.getElementById('date-end').value;

      const clearBtn = document.getElementById('clear-search');
      if (q) clearBtn.classList.remove('hidden');
      else clearBtn.classList.add('hidden');

      const clearDateBtn = document.getElementById('clear-date-btn');
      if (dateStart || dateEnd) clearDateBtn.classList.remove('hidden');
      else clearDateBtn.classList.add('hidden');

      const startNums = dateStart ? parseDateNums(dateStart) : [];
      const endNums = dateEnd ? parseDateNums(dateEnd) : [];
      const weekParts = weekRange ? weekRange.split('_').map(Number) : [];

      filteredList = baseList.filter(d => {{
        // Favorite filter
        if (onlyFav && !isSeminarFavorited(d['序號'])) return false;

        // Today filter
        if (onlyToday && !isSeminarToday(d)) return false;

        // Mode filter
        if (mode && d['線上/實體'] !== mode) return false;

        // Week group filter (Monday ~ Sunday)
        if (weekParts.length === 2) {{
          const itemNums = parseDateNums(d['日期']);
          if (itemNums.length === 0) return false;
          const itemStart = itemNums[0];
          const itemEnd = itemNums.length >= 2 ? itemNums[1] : itemNums[0];
          if (itemEnd < weekParts[0] || itemStart > weekParts[1]) return false;
        }}

        // Date range filter (supports start date, end date, and multi-day seminar overlap)
        if (startNums.length > 0 || endNums.length > 0) {{
          const itemNums = parseDateNums(d['日期']);
          if (itemNums.length === 0) return false;
          const itemStart = itemNums[0];
          const itemEnd = itemNums.length >= 2 ? itemNums[1] : itemNums[0];
          if (startNums.length > 0 && itemEnd < startNums[0]) return false;
          if (endNums.length > 0 && itemStart > endNums[0]) return false;
        }}

        // Search query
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
        if (t === 'AI' || t === 'AI媒體識讀') colorClass = 'bg-purple-100 text-purple-700 border-purple-200';
        else if (t === '媒體素養' || t === '媒體素養融入課程') colorClass = 'bg-rose-100 text-rose-700 border-rose-200';
        else if (t === '短影音識讀' || t === '影像教育') colorClass = 'bg-pink-100 text-pink-700 border-pink-200';
        else if (t === '科技') colorClass = 'bg-blue-100 text-blue-700 border-blue-200';
        else if (t === '資訊科技') colorClass = 'bg-sky-100 text-sky-700 border-sky-200';
        else if (t === '生活科技') colorClass = 'bg-amber-100 text-amber-700 border-amber-200';
        else if (t === 'gemini') colorClass = 'bg-teal-100 text-teal-700 border-teal-200';
        else if (t === 'canva') colorClass = 'bg-cyan-100 text-cyan-700 border-cyan-200';
        return `<span class="inline-block px-1.5 py-0.2 rounded text-[10px] font-medium border ${{colorClass}} mr-1 mb-1">${{t}}</span>`;
      }}).join('');
    }}

    function generateCalendarUrl(item) {{
      const title = encodeURIComponent(item['研習名稱']);
      const m = item['日期'].match(/(\\d{{4}})[/\\-](\\d{{1,2}})[/\\-](\\d{{1,2}})/);
      let datesParam = '';
      if (m) {{
        const y = m[1];
        const mo = m[2].padStart(2, '0');
        const d = m[3].padStart(2, '0');
        const isEvening = (item['日期'] || '').includes('20:00');
        datesParam = isEvening
          ? `&dates=${{y}}${{mo}}${{d}}T200000/${{y}}${{mo}}${{d}}T210000`
          : `&dates=${{y}}${{mo}}${{d}}T090000/${{y}}${{mo}}${{d}}T160000`;
      }}
      const details = encodeURIComponent(
        `【研習活動】${{item['研習名稱']}}\\n` +
        `【講師】${{item['講師'] || '無'}}\\n` +
        `【辦理單位】${{item['辦理單位'] || ''}}\\n` +
        `【線上Meet/說明】${{item['meet網址'] || '實體研習'}}\\n` +
        `【全教網報名】${{item['研習報名網址']}}\\n\\n` +
        `【課程大綱】\\n${{item['研習大綱'] || ''}}`
      );
      const loc = encodeURIComponent(item['研習地點'] || item['meet網址'] || '全教網研習');
      return `https://calendar.google.com/calendar/render?action=TEMPLATE&text=${{title}}${{datesParam}}&details=${{details}}&location=${{loc}}`;
    }}

    function render() {{
      const cardsContainer = document.getElementById('container-cards');
      const listContainer = document.getElementById('container-list');
      const tbody = document.getElementById('table-body');
      const emptyState = document.getElementById('empty-state');
      const counter = document.getElementById('filtered-count');

      counter.innerText = filteredList.length;

      if (filteredList.length === 0) {{
        cardsContainer.innerHTML = '';
        tbody.innerHTML = '';
        cardsContainer.classList.add('hidden');
        listContainer.classList.add('hidden');
        emptyState.classList.remove('hidden');
        return;
      }}

      emptyState.classList.add('hidden');

      // Toggle display mode container
      if (currentViewMode === 'cards') {{
        cardsContainer.classList.remove('hidden');
        listContainer.classList.add('hidden');
      }} else {{
        cardsContainer.classList.add('hidden');
        listContainer.classList.remove('hidden');
      }}

      // 1. Render Cards Mode
      let cardsHtml = '';
      filteredList.forEach((d, idx) => {{
        const isFav = isSeminarFavorited(d['序號']);
        const isToday = isSeminarToday(d);
        const calUrl = generateCalendarUrl(d);

        let meetArea = '';
        if (d['meet網址']) {{
          if (d['meet網址'].startsWith('http') && !d['meet網址'].includes('\\n')) {{
            const isYouTube = d['meet網址'].includes('youtube.com') || d['meet網址'].includes('youtu.be');
            meetArea = isYouTube ? `
              <div class="mt-2.5">
                <a href="${{d['meet網址']}}" target="_blank"
                   class="w-full inline-flex items-center justify-center gap-1.5 px-3 py-1.5 rounded-lg bg-rose-600 hover:bg-rose-500 text-white text-xs font-semibold shadow-sm transition">
                  <i class="fa-brands fa-youtube text-sm"></i>
                  <span>觀看 YouTube 直播 / 影片</span>
                </a>
              </div>
            ` : `
              <div class="mt-2.5">
                <a href="${{d['meet網址']}}" target="_blank"
                   class="w-full inline-flex items-center justify-center gap-1.5 px-3 py-1.5 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-semibold shadow-sm transition">
                  <i class="fa-solid fa-video"></i>
                  <span>進入 Meet / 線上教室</span>
                </a>
              </div>
            `;
          }} else {{
            meetArea = `
              <div class="mt-2 text-[11px] bg-emerald-50 border border-emerald-200 text-emerald-800 px-2.5 py-1 rounded-lg flex items-center gap-1.5">
                <i class="fa-solid fa-envelope text-emerald-600"></i>
                <span class="truncate">${{d['meet網址']}}</span>
              </div>
            `;
          }}
        }}

        cardsHtml += `
          <div class="bg-white rounded-2xl shadow-sm border border-slate-200 hover:shadow-md transition p-4 sm:p-5 flex flex-col justify-between relative group ${{isFav ? 'card-fav-active' : ''}}">
            <div>
              <!-- Top Row: Date + Badges + Favorite -->
              <div class="flex items-center justify-between gap-2 mb-2">
                <div class="flex items-center gap-1.5 flex-wrap">
                  <span class="text-xs font-mono font-semibold px-2 py-0.5 rounded-md bg-slate-100 text-slate-700 flex items-center gap-1">
                    <i class="fa-regular fa-calendar text-[10px] text-slate-400"></i>
                    ${{d['日期'].split('至')[0]}}
                  </span>
                  ${{isToday ? '<span class="text-[10px] font-bold px-2 py-0.5 rounded-full bg-amber-500 text-white animate-pulse"><i class="fa-solid fa-fire mr-1"></i>今日開課</span>' : ''}}
                  ${{getModeBadge(d['線上/實體'])}}
                </div>

                <button onclick="toggleFavorite(${{d['序號']}}, event)" title="${{isFav ? '取消收藏' : '加入最愛'}}"
                        class="w-8 h-8 rounded-full flex items-center justify-center transition ${{isFav ? 'bg-rose-50 text-rose-500 hover:bg-rose-100' : 'text-slate-300 hover:text-rose-500 hover:bg-slate-100'}}">
                  <i class="${{isFav ? 'fa-solid fa-heart text-base' : 'fa-regular fa-heart text-sm'}}"></i>
                </button>
              </div>

              <!-- Title -->
              <h3 onclick="openModal(${{d['序號']}})"
                  class="font-bold text-slate-900 text-sm sm:text-base leading-snug cursor-pointer hover:text-indigo-600 transition line-clamp-2">
                ${{d['研習名稱']}}
              </h3>

              <!-- Categories -->
              <div class="mt-2 flex flex-wrap gap-1">
                ${{getCategoryTags(d['上述主題分類'])}}
              </div>

              <!-- Details Box -->
              <div class="mt-3 text-xs text-slate-600 space-y-1.5 bg-slate-50/80 p-3 rounded-xl border border-slate-100">
                <div class="flex items-center gap-1.5">
                  <i class="fa-solid fa-chalkboard-user text-slate-400 w-4 text-center"></i>
                  <span class="text-slate-500">講師：</span>
                  <span class="font-medium text-slate-800">${{d['講師'] || '無註明'}}</span>
                </div>
                <div class="flex items-center gap-1.5">
                  <i class="fa-solid fa-school text-slate-400 w-4 text-center"></i>
                  <span class="text-slate-500">單位：</span>
                  <span class="font-medium text-slate-700 truncate">${{d['辦理單位'] || '無'}}</span>
                </div>
                <div class="flex items-center gap-1.5">
                  <i class="fa-solid fa-location-dot text-slate-400 w-4 text-center"></i>
                  <span class="text-slate-500">地點：</span>
                  <span class="text-slate-700 truncate">${{d['研習地點'] || '線上教室'}}</span>
                </div>
              </div>

              <!-- Meet Area -->
              ${{meetArea}}
            </div>

            <!-- Bottom Actions -->
            <div class="pt-4 mt-3 border-t border-slate-100 flex items-center justify-between gap-2">
              <a href="${{calUrl}}" target="_blank" title="一鍵加入 Google 行事曆"
                 class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-amber-50 hover:bg-amber-100 text-amber-800 border border-amber-200 text-xs font-semibold transition">
                <i class="fa-solid fa-calendar-plus text-amber-600"></i>
                <span>加到日曆</span>
              </a>

              <div class="flex items-center gap-1.5">
                <button onclick="openModal(${{d['序號']}})"
                        class="px-2.5 py-1.5 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-medium transition" title="查看詳細大綱">
                  <i class="fa-solid fa-file-lines mr-1 text-slate-500"></i>大綱
                </button>
                <a href="${{d['研習報名網址']}}" target="_blank"
                   class="px-3 py-1.5 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-semibold shadow-sm transition inline-flex items-center gap-1">
                  <span>報名</span>
                  <i class="fa-solid fa-arrow-up-right-from-square text-[10px]"></i>
                </a>
              </div>
            </div>
          </div>
        `;
      }});
      cardsContainer.innerHTML = cardsHtml;

      // 2. Render List / Table Mode (條列式)
      let tableHtml = '';
      filteredList.forEach((d, idx) => {{
        const isOdd = idx % 2 === 0;
        const rowClass = isOdd ? 'zebra-odd' : 'bg-white';
        const isFav = isSeminarFavorited(d['序號']);
        const isToday = isSeminarToday(d);
        const calUrl = generateCalendarUrl(d);

        let meetBtn = '';
        if (d['meet網址']) {{
          if (d['meet網址'].startsWith('http') && !d['meet網址'].includes('\\n')) {{
            const isYouTube = d['meet網址'].includes('youtube.com') || d['meet網址'].includes('youtu.be');
            meetBtn = isYouTube
              ? `<a href="${{d['meet網址']}}" target="_blank" title="觀看 YouTube 直播 / 影片" class="p-1.5 rounded-lg bg-rose-50 text-rose-600 hover:bg-rose-100 transition inline-block"><i class="fa-brands fa-youtube"></i></a>`
              : `<a href="${{d['meet網址']}}" target="_blank" title="進入 Meet 視訊" class="p-1.5 rounded-lg bg-emerald-50 text-emerald-600 hover:bg-emerald-100 transition inline-block"><i class="fa-solid fa-video"></i></a>`;
          }} else {{
            meetBtn = `<button onclick="openModal(${{d['序號']}})" title="${{d['meet網址']}}" class="p-1.5 rounded-lg bg-amber-50 text-amber-600 hover:bg-amber-100 transition inline-block"><i class="fa-solid fa-envelope"></i></button>`;
          }}
        }}

        tableHtml += `
          <tr class="${{rowClass}} transition">
            <td class="py-3 px-2 text-center">
              <button onclick="toggleFavorite(${{d['序號']}}, event)" class="text-sm ${{isFav ? 'text-rose-500' : 'text-slate-300 hover:text-rose-500'}}">
                <i class="${{isFav ? 'fa-solid fa-heart' : 'fa-regular fa-heart'}}"></i>
              </button>
            </td>
            <td class="py-3 px-2 text-center text-slate-400 font-mono">${{idx + 1}}</td>
            <td class="py-3 px-3 text-slate-600 font-mono whitespace-nowrap">
              ${{d['日期'].replace('至', '<br>至 ')}}
              ${{isToday ? '<br><span class="text-[9px] px-1.5 rounded bg-amber-500 text-white font-bold">今日</span>' : ''}}
            </td>
            <td class="py-3 px-4">
              <a href="javascript:void(0)" onclick="openModal(${{d['序號']}})" class="font-semibold text-slate-900 hover:text-indigo-600 transition line-clamp-2">
                ${{d['研習名稱']}}
              </a>
              <div class="mt-1 flex items-center gap-2 text-[11px] text-slate-400">
                <span><i class="fa-solid fa-location-dot mr-1 text-slate-300"></i>${{d['研習地點'] || '線上教室'}}</span>
              </div>
            </td>
            <td class="py-3 px-2 text-center whitespace-nowrap">${{getModeBadge(d['線上/實體'])}}</td>
            <td class="py-3 px-3">${{getCategoryTags(d['上述主題分類'])}}</td>
            <td class="py-3 px-3 font-medium text-slate-800">${{d['講師'] || '<span class="text-slate-300">-</span>'}}</td>
            <td class="py-3 px-3 text-slate-600 text-[11px]">${{d['辦理單位'] || '<span class="text-slate-300">-</span>'}}</td>
            <td class="py-3 px-3 text-center whitespace-nowrap">
              <div class="inline-flex items-center gap-1.5">
                <a href="${{calUrl}}" target="_blank" title="加到 Google 行事曆" class="p-1.5 rounded-lg bg-amber-50 text-amber-600 hover:bg-amber-100 transition">
                  <i class="fa-solid fa-calendar-plus"></i>
                </a>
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

      const todayBadge = document.getElementById('modal-today-badge');
      if (isSeminarToday(item)) {{
        todayBadge.classList.remove('hidden');
      }} else {{
        todayBadge.classList.add('hidden');
      }}

      const calUrl = generateCalendarUrl(item);
      document.getElementById('modal-cal-btn').onclick = () => window.open(calUrl, '_blank');

      document.getElementById('modal-mode-badge').innerHTML = getModeBadge(item['線上/實體']);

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

    window.addEventListener('keydown', e => {{
      if (e.key === 'Escape') closeModal();
    }});

    function dateToNum(dt) {{
      return dt.getFullYear() * 10000 + (dt.getMonth() + 1) * 100 + dt.getDate();
    }}

    function fmtRocShort(dt) {{
      const roc = dt.getFullYear() - 1911;
      const m = String(dt.getMonth() + 1).padStart(2, '0');
      const d = String(dt.getDate()).padStart(2, '0');
      return `${{roc}}/${{m}}/${{d}}`;
    }}

    function populateWeekFilter() {{
      const selectEl = document.getElementById('week-filter');
      if (!selectEl) return;

      const weekMap = new Map();
      SEMINAR_DATA.forEach(d => {{
        const nums = parseDateNums(d['日期']);
        if (nums.length === 0) return;
        const first = nums[0];
        const y = Math.floor(first / 10000);
        const m = Math.floor((first % 10000) / 100);
        const day = first % 100;
        const dt = new Date(y, m - 1, day);
        const dow = dt.getDay(); // 0=Sun, 1=Mon ... 6=Sat
        const diffToMon = dow === 0 ? -6 : 1 - dow;
        const mon = new Date(dt);
        mon.setDate(dt.getDate() + diffToMon);
        const sun = new Date(mon);
        sun.setDate(mon.getDate() + 6);

        const monNum = dateToNum(mon);
        const sunNum = dateToNum(sun);
        const key = `${{monNum}}_${{sunNum}}`;
        if (!weekMap.has(key)) {{
          weekMap.set(key, {{ monNum, sunNum, mon, sun }});
        }}
      }});

      const sortedWeeks = [...weekMap.values()].sort((a, b) => a.monNum - b.monNum);
      sortedWeeks.forEach(w => {{
        // Count seminars overlapping this Monday~Sunday week
        const count = SEMINAR_DATA.filter(d => {{
          const nums = parseDateNums(d['日期']);
          if (nums.length === 0) return false;
          const s = nums[0];
          const e = nums.length >= 2 ? nums[1] : nums[0];
          return e >= w.monNum && s <= w.sunNum;
        }}).length;

        const opt = document.createElement('option');
        opt.value = `${{w.monNum}}_${{w.sunNum}}`;
        opt.textContent = `${{fmtRocShort(w.mon)}}(一) ~ ${{fmtRocShort(w.sun)}}(日) (${{count}} 筆)`;
        selectEl.appendChild(opt);
      }});
    }}

    // Initialize
    populateWeekFilter();
    updateKpis();
    render();
  </script>
</body>
</html>
'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_template)

print('Generated dual-mode (cards & list for all categories) index.html successfully!')

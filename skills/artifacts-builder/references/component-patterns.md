# Component Patterns

Claude.ai HTML Artifacts에서 사용하는 React 컴포넌트 패턴, shadcn/ui 활용, 상태 관리 전략.

---

## Artifact 컴포넌트 아키텍처

### 단일 파일 구조

Artifact는 단일 HTML 파일 내에서 React + Tailwind + shadcn/ui를 사용한다. 모든 컴포넌트, 상태, 스타일이 하나의 파일에 포함됨.

```
구조:
  1. Import 영역 (CDN)
  2. 유틸리티 함수
  3. 타입 정의
  4. 하위 컴포넌트
  5. 메인 App 컴포넌트
  6. 렌더링 (ReactDOM.createRoot)
```

### shadcn/ui 컴포넌트 임베딩

```typescript
// shadcn/ui 컴포넌트를 Artifact 내에서 직접 구현
// CDN에서 사용할 수 없으므로 핵심 컴포넌트만 인라인

// Button
function Button({
  children,
  variant = 'default',
  size = 'default',
  className = '',
  ...props
}: {
  children: React.ReactNode;
  variant?: 'default' | 'destructive' | 'outline' | 'ghost';
  size?: 'default' | 'sm' | 'lg' | 'icon';
  className?: string;
  [key: string]: any;
}) {
  const variants = {
    default: 'bg-primary text-primary-foreground hover:bg-primary/90',
    destructive: 'bg-destructive text-destructive-foreground hover:bg-destructive/90',
    outline: 'border border-input bg-background hover:bg-accent',
    ghost: 'hover:bg-accent hover:text-accent-foreground',
  };

  const sizes = {
    default: 'h-10 px-4 py-2',
    sm: 'h-9 px-3 text-sm',
    lg: 'h-11 px-8',
    icon: 'h-10 w-10',
  };

  return (
    <button
      className={`inline-flex items-center justify-center rounded-md font-medium
        transition-colors focus-visible:outline-none focus-visible:ring-2
        focus-visible:ring-ring disabled:pointer-events-none disabled:opacity-50
        ${variants[variant]} ${sizes[size]} ${className}`}
      {...props}
    >
      {children}
    </button>
  );
}

// Card
function Card({ children, className = '' }: { children: React.ReactNode; className?: string }) {
  return (
    <div className={`rounded-lg border bg-card text-card-foreground shadow-sm ${className}`}>
      {children}
    </div>
  );
}

function CardHeader({ children, className = '' }: { children: React.ReactNode; className?: string }) {
  return <div className={`flex flex-col space-y-1.5 p-6 ${className}`}>{children}</div>;
}

function CardContent({ children, className = '' }: { children: React.ReactNode; className?: string }) {
  return <div className={`p-6 pt-0 ${className}`}>{children}</div>;
}

// Input
function Input({
  className = '',
  type = 'text',
  ...props
}: React.InputHTMLAttributes<HTMLInputElement> & { className?: string }) {
  return (
    <input
      type={type}
      className={`flex h-10 w-full rounded-md border border-input bg-background
        px-3 py-2 text-sm ring-offset-background placeholder:text-muted-foreground
        focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring
        disabled:cursor-not-allowed disabled:opacity-50 ${className}`}
      {...props}
    />
  );
}
```

---

## 상태 관리 패턴

### Pattern 1: useReducer로 복잡한 상태

```typescript
// 여러 상태가 서로 연관될 때

interface AppState {
  items: Item[];
  selectedId: string | null;
  filter: string;
  sortBy: 'name' | 'date' | 'status';
  isLoading: boolean;
}

type Action =
  | { type: 'ADD_ITEM'; payload: Item }
  | { type: 'REMOVE_ITEM'; payload: string }
  | { type: 'SELECT_ITEM'; payload: string | null }
  | { type: 'SET_FILTER'; payload: string }
  | { type: 'SET_SORT'; payload: 'name' | 'date' | 'status' }
  | { type: 'SET_LOADING'; payload: boolean };

function reducer(state: AppState, action: Action): AppState {
  switch (action.type) {
    case 'ADD_ITEM':
      return { ...state, items: [...state.items, action.payload] };
    case 'REMOVE_ITEM':
      return {
        ...state,
        items: state.items.filter(i => i.id !== action.payload),
        selectedId: state.selectedId === action.payload ? null : state.selectedId,
      };
    case 'SELECT_ITEM':
      return { ...state, selectedId: action.payload };
    case 'SET_FILTER':
      return { ...state, filter: action.payload };
    case 'SET_SORT':
      return { ...state, sortBy: action.payload };
    case 'SET_LOADING':
      return { ...state, isLoading: action.payload };
    default:
      return state;
  }
}

function App() {
  const [state, dispatch] = React.useReducer(reducer, initialState);
  // ...
}
```

### Pattern 2: Context로 전역 상태

```typescript
// 다크모드, 사용자 설정 등 전역 상태

interface ThemeContextType {
  theme: 'light' | 'dark';
  toggleTheme: () => void;
}

const ThemeContext = React.createContext<ThemeContextType>({
  theme: 'light',
  toggleTheme: () => {},
});

function ThemeProvider({ children }: { children: React.ReactNode }) {
  const [theme, setTheme] = React.useState<'light' | 'dark'>('light');

  const toggleTheme = React.useCallback(() => {
    setTheme(prev => prev === 'light' ? 'dark' : 'light');
  }, []);

  return (
    <ThemeContext.Provider value={{ theme, toggleTheme }}>
      <div className={theme === 'dark' ? 'dark' : ''}>
        {children}
      </div>
    </ThemeContext.Provider>
  );
}

function useTheme() {
  return React.useContext(ThemeContext);
}
```

### Pattern 3: 로컬 스토리지 동기화

```typescript
function useLocalStorage<T>(key: string, initialValue: T) {
  const [storedValue, setStoredValue] = React.useState<T>(() => {
    try {
      const item = window.localStorage.getItem(key);
      return item ? JSON.parse(item) : initialValue;
    } catch {
      return initialValue;
    }
  });

  const setValue = React.useCallback((value: T | ((val: T) => T)) => {
    setStoredValue(prev => {
      const valueToStore = value instanceof Function ? value(prev) : value;
      window.localStorage.setItem(key, JSON.stringify(valueToStore));
      return valueToStore;
    });
  }, [key]);

  return [storedValue, setValue] as const;
}
```

---

## 레이아웃 패턴

### Dashboard Layout

```typescript
function DashboardLayout({ children }: { children: React.ReactNode }) {
  const [sidebarOpen, setSidebarOpen] = React.useState(true);

  return (
    <div className="flex h-screen bg-background">
      {/* 사이드바 */}
      <aside
        className={`${sidebarOpen ? 'w-64' : 'w-16'}
          flex flex-col border-r bg-card transition-all duration-300`}
      >
        <div className="flex h-14 items-center border-b px-4">
          {sidebarOpen && <span className="font-semibold">Dashboard</span>}
          <button
            onClick={() => setSidebarOpen(!sidebarOpen)}
            className="ml-auto rounded p-1 hover:bg-accent"
            aria-label={sidebarOpen ? '사이드바 접기' : '사이드바 펼치기'}
          >
            {sidebarOpen ? '<' : '>'}
          </button>
        </div>
        <nav className="flex-1 space-y-1 p-2" aria-label="메인 내비게이션">
          {/* 네비게이션 아이템 */}
        </nav>
      </aside>

      {/* 메인 콘텐츠 */}
      <div className="flex flex-1 flex-col overflow-hidden">
        <header className="flex h-14 items-center border-b px-6">
          {/* 헤더 */}
        </header>
        <main className="flex-1 overflow-y-auto p-6">
          {children}
        </main>
      </div>
    </div>
  );
}
```

### Tab Layout

```typescript
function Tabs({
  tabs,
  activeTab,
  onChange,
}: {
  tabs: { id: string; label: string; content: React.ReactNode }[];
  activeTab: string;
  onChange: (id: string) => void;
}) {
  return (
    <div>
      <div role="tablist" className="flex border-b" aria-label="탭 내비게이션">
        {tabs.map(tab => (
          <button
            key={tab.id}
            role="tab"
            aria-selected={activeTab === tab.id}
            aria-controls={`tabpanel-${tab.id}`}
            id={`tab-${tab.id}`}
            onClick={() => onChange(tab.id)}
            className={`px-4 py-2 text-sm font-medium transition-colors
              ${activeTab === tab.id
                ? 'border-b-2 border-primary text-primary'
                : 'text-muted-foreground hover:text-foreground'
              }`}
          >
            {tab.label}
          </button>
        ))}
      </div>
      {tabs.map(tab => (
        <div
          key={tab.id}
          role="tabpanel"
          id={`tabpanel-${tab.id}`}
          aria-labelledby={`tab-${tab.id}`}
          hidden={activeTab !== tab.id}
          className="py-4"
        >
          {tab.content}
        </div>
      ))}
    </div>
  );
}
```

### Bento Grid

```typescript
function BentoGrid({ children }: { children: React.ReactNode }) {
  return (
    <div className="grid auto-rows-[minmax(180px,auto)] grid-cols-1 gap-4
                    md:grid-cols-2 lg:grid-cols-3">
      {children}
    </div>
  );
}

function BentoItem({
  children,
  span = 1,
  className = '',
}: {
  children: React.ReactNode;
  span?: 1 | 2 | 3;
  className?: string;
}) {
  const spanClass = {
    1: '',
    2: 'md:col-span-2',
    3: 'md:col-span-2 lg:col-span-3',
  };

  return (
    <Card className={`overflow-hidden ${spanClass[span]} ${className}`}>
      {children}
    </Card>
  );
}
```

---

## 인터랙션 패턴

### Modal / Dialog

```typescript
function Dialog({
  open,
  onClose,
  title,
  children,
}: {
  open: boolean;
  onClose: () => void;
  title: string;
  children: React.ReactNode;
}) {
  React.useEffect(() => {
    if (open) {
      document.body.style.overflow = 'hidden';
    }
    return () => {
      document.body.style.overflow = '';
    };
  }, [open]);

  if (!open) return null;

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center"
      role="presentation"
    >
      {/* 오버레이 */}
      <div
        className="fixed inset-0 bg-black/50"
        onClick={onClose}
        aria-hidden="true"
      />

      {/* 다이얼로그 */}
      <div
        role="dialog"
        aria-modal="true"
        aria-labelledby="dialog-title"
        className="relative z-50 w-full max-w-lg rounded-lg bg-background p-6 shadow-lg"
        onKeyDown={(e) => {
          if (e.key === 'Escape') onClose();
        }}
      >
        <h2 id="dialog-title" className="text-lg font-semibold">
          {title}
        </h2>
        <div className="mt-4">{children}</div>
      </div>
    </div>
  );
}
```

### Toast / Notification

```typescript
interface Toast {
  id: string;
  message: string;
  type: 'success' | 'error' | 'info';
}

function useToast() {
  const [toasts, setToasts] = React.useState<Toast[]>([]);

  const addToast = React.useCallback((message: string, type: Toast['type'] = 'info') => {
    const id = Math.random().toString(36).slice(2);
    setToasts(prev => [...prev, { id, message, type }]);

    setTimeout(() => {
      setToasts(prev => prev.filter(t => t.id !== id));
    }, 3000);
  }, []);

  const removeToast = React.useCallback((id: string) => {
    setToasts(prev => prev.filter(t => t.id !== id));
  }, []);

  return { toasts, addToast, removeToast };
}

function ToastContainer({ toasts, removeToast }: {
  toasts: Toast[];
  removeToast: (id: string) => void;
}) {
  return (
    <div
      className="fixed bottom-4 right-4 z-50 space-y-2"
      aria-live="polite"
      aria-label="알림"
    >
      {toasts.map(toast => (
        <div
          key={toast.id}
          className={`flex items-center gap-2 rounded-lg px-4 py-3 text-sm shadow-lg
            ${toast.type === 'success' ? 'bg-green-600 text-white' : ''}
            ${toast.type === 'error' ? 'bg-red-600 text-white' : ''}
            ${toast.type === 'info' ? 'bg-foreground text-background' : ''}
          `}
          role="status"
        >
          <span>{toast.message}</span>
          <button
            onClick={() => removeToast(toast.id)}
            className="ml-2 rounded hover:bg-white/20"
            aria-label="알림 닫기"
          >
            x
          </button>
        </div>
      ))}
    </div>
  );
}
```

### Drag and Drop (간이)

```typescript
function useDragAndDrop<T extends { id: string }>(initialItems: T[]) {
  const [items, setItems] = React.useState(initialItems);
  const [draggedId, setDraggedId] = React.useState<string | null>(null);

  const handleDragStart = (id: string) => {
    setDraggedId(id);
  };

  const handleDragOver = (e: React.DragEvent, targetId: string) => {
    e.preventDefault();
    if (draggedId === null || draggedId === targetId) return;

    setItems(prev => {
      const newItems = [...prev];
      const dragIdx = newItems.findIndex(i => i.id === draggedId);
      const targetIdx = newItems.findIndex(i => i.id === targetId);
      const [removed] = newItems.splice(dragIdx, 1);
      newItems.splice(targetIdx, 0, removed);
      return newItems;
    });
  };

  const handleDragEnd = () => {
    setDraggedId(null);
  };

  return { items, draggedId, handleDragStart, handleDragOver, handleDragEnd };
}
```

---

## 데이터 시각화 패턴

### 간단한 차트 (SVG 기반)

```typescript
function BarChart({
  data,
  width = 400,
  height = 200,
}: {
  data: { label: string; value: number }[];
  width?: number;
  height?: number;
}) {
  const maxValue = Math.max(...data.map(d => d.value));
  const barWidth = (width - 40) / data.length - 4;
  const chartHeight = height - 30;

  return (
    <svg
      width={width}
      height={height}
      role="img"
      aria-label="막대 차트"
    >
      {data.map((d, i) => {
        const barHeight = (d.value / maxValue) * chartHeight;
        const x = 40 + i * (barWidth + 4);
        const y = chartHeight - barHeight;

        return (
          <g key={d.label}>
            <rect
              x={x}
              y={y}
              width={barWidth}
              height={barHeight}
              className="fill-primary"
              rx={2}
            >
              <title>{`${d.label}: ${d.value}`}</title>
            </rect>
            <text
              x={x + barWidth / 2}
              y={height - 5}
              textAnchor="middle"
              className="fill-muted-foreground text-xs"
            >
              {d.label}
            </text>
          </g>
        );
      })}
    </svg>
  );
}
```

### 테이블 (정렬/필터)

```typescript
function DataTable<T extends Record<string, any>>({
  data,
  columns,
}: {
  data: T[];
  columns: { key: keyof T; label: string; sortable?: boolean }[];
}) {
  const [sortKey, setSortKey] = React.useState<keyof T | null>(null);
  const [sortDir, setSortDir] = React.useState<'asc' | 'desc'>('asc');
  const [filter, setFilter] = React.useState('');

  const sorted = React.useMemo(() => {
    let result = [...data];

    if (filter) {
      result = result.filter(row =>
        Object.values(row).some(v =>
          String(v).toLowerCase().includes(filter.toLowerCase())
        )
      );
    }

    if (sortKey) {
      result.sort((a, b) => {
        const aVal = a[sortKey];
        const bVal = b[sortKey];
        const cmp = aVal < bVal ? -1 : aVal > bVal ? 1 : 0;
        return sortDir === 'asc' ? cmp : -cmp;
      });
    }

    return result;
  }, [data, sortKey, sortDir, filter]);

  const handleSort = (key: keyof T) => {
    if (sortKey === key) {
      setSortDir(d => d === 'asc' ? 'desc' : 'asc');
    } else {
      setSortKey(key);
      setSortDir('asc');
    }
  };

  return (
    <div>
      <Input
        placeholder="검색..."
        value={filter}
        onChange={e => setFilter(e.target.value)}
        className="mb-4 max-w-sm"
      />
      <div className="overflow-x-auto rounded-md border">
        <table className="w-full text-sm">
          <thead>
            <tr className="border-b bg-muted/50">
              {columns.map(col => (
                <th
                  key={String(col.key)}
                  className="px-4 py-3 text-left font-medium"
                >
                  {col.sortable ? (
                    <button
                      onClick={() => handleSort(col.key)}
                      className="flex items-center gap-1 hover:text-foreground"
                    >
                      {col.label}
                      {sortKey === col.key && (sortDir === 'asc' ? ' ^' : ' v')}
                    </button>
                  ) : (
                    col.label
                  )}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {sorted.map((row, i) => (
              <tr key={i} className="border-b hover:bg-muted/50">
                {columns.map(col => (
                  <td key={String(col.key)} className="px-4 py-3">
                    {String(row[col.key])}
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <p className="mt-2 text-xs text-muted-foreground">
        {sorted.length}개 결과
      </p>
    </div>
  );
}
```

---

## 다크모드 패턴

```typescript
// CSS 변수 기반 테마
const themeStyles = `
  :root {
    --background: 0 0% 100%;
    --foreground: 222.2 84% 4.9%;
    --card: 0 0% 100%;
    --card-foreground: 222.2 84% 4.9%;
    --primary: 222.2 47.4% 11.2%;
    --primary-foreground: 210 40% 98%;
    --muted: 210 40% 96%;
    --muted-foreground: 215.4 16.3% 46.9%;
    --accent: 210 40% 96%;
    --accent-foreground: 222.2 47.4% 11.2%;
    --destructive: 0 84.2% 60.2%;
    --border: 214.3 31.8% 91.4%;
    --input: 214.3 31.8% 91.4%;
    --ring: 222.2 84% 4.9%;
  }

  .dark {
    --background: 222.2 84% 4.9%;
    --foreground: 210 40% 98%;
    --card: 222.2 84% 4.9%;
    --card-foreground: 210 40% 98%;
    --primary: 210 40% 98%;
    --primary-foreground: 222.2 47.4% 11.2%;
    --muted: 217.2 32.6% 17.5%;
    --muted-foreground: 215 20.2% 65.1%;
    --accent: 217.2 32.6% 17.5%;
    --accent-foreground: 210 40% 98%;
    --destructive: 0 62.8% 30.6%;
    --border: 217.2 32.6% 17.5%;
    --input: 217.2 32.6% 17.5%;
    --ring: 212.7 26.8% 83.9%;
  }
`;
```

---

## 안티패턴

| 안티패턴 | 문제 | 해결 |
|----------|------|------|
| 인라인 스타일 남발 | 유지보수 어려움, 다크모드 깨짐 | Tailwind CSS 클래스 |
| 접근성 무시 | 키보드/스크린리더 미지원 | role, aria-*, label 추가 |
| 하드코딩된 색상 | 다크모드 미지원 | CSS 변수 사용 |
| 거대한 App 컴포넌트 | 가독성 저하 | 기능별 컴포넌트 분리 |
| setTimeout으로 애니메이션 | 불안정, 성능 문제 | CSS transition/animation |
| 이벤트 핸들러 인라인 정의 | 매 렌더 새 함수 생성 | useCallback |

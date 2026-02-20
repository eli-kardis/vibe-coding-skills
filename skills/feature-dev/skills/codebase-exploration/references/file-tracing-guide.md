# File Tracing Guide

## Quick Reference: File Location Patterns

### By Framework

#### Next.js / React
```
app/                    # App Router pages
pages/                  # Pages Router (legacy)
components/             # Reusable UI components
lib/                    # Utility functions
hooks/                  # Custom React hooks
context/                # React Context providers
services/               # API client services
types/                  # TypeScript types
```

#### Node.js / Express
```
routes/                 # API route handlers
controllers/            # Request handlers
services/               # Business logic
models/                 # Data models
middleware/             # Express middleware
utils/                  # Helper functions
config/                 # Configuration
```

#### Python / Django / FastAPI
```
views.py / routes.py    # Request handlers
models.py               # Database models
services/               # Business logic
schemas/                # Pydantic schemas
utils/                  # Helpers
tests/                  # Test files
```

---

## Tracing Checklist

### For API Endpoints

1. [ ] Find route definition
2. [ ] Identify middleware (auth, validation)
3. [ ] Trace controller/handler
4. [ ] Follow service calls
5. [ ] Track database operations
6. [ ] Note response formatting

### For UI Components

1. [ ] Find component file
2. [ ] Identify props interface
3. [ ] Trace state management
4. [ ] Follow event handlers
5. [ ] Note child components
6. [ ] Check styling approach

### For Background Jobs

1. [ ] Find job definition
2. [ ] Identify trigger/schedule
3. [ ] Trace job execution
4. [ ] Note error handling
5. [ ] Check retry logic
6. [ ] Track side effects

---

## Common Import Patterns

### Absolute Imports
```typescript
import { UserService } from '@/services/user'
import { Button } from '~/components/ui/button'
```

### Relative Imports
```typescript
import { helper } from './utils'
import { Parent } from '../Parent'
```

### Barrel Exports
```typescript
// index.ts
export * from './Button'
export * from './Input'
```

---

## Tracing Tips

1. **Use IDE "Go to Definition"**: Fastest way to jump between files
2. **Search for usages**: Find all places a function is called
3. **Check re-exports**: Barrel files can hide true locations
4. **Follow type definitions**: Types reveal expected data shapes
5. **Read test files**: Tests show how code should be used

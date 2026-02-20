# Code Review Checklist

## General

- [ ] Code compiles without errors
- [ ] All tests pass
- [ ] No debug/console.log statements
- [ ] No commented-out code
- [ ] No TODO comments (create issues instead)

## Naming

- [ ] Variable names describe what they hold
- [ ] Function names describe what they do
- [ ] No abbreviations (unless widely known)
- [ ] Boolean names start with is/has/can/should
- [ ] Consistent naming across similar concepts

## Functions

- [ ] Single responsibility (does one thing)
- [ ] Less than 30 lines (ideally < 15)
- [ ] Max 3-4 parameters
- [ ] Clear return type
- [ ] Handles edge cases

## Error Handling

- [ ] All async has try/catch
- [ ] Errors are logged with context
- [ ] User errors are clear and helpful
- [ ] System errors don't expose internals
- [ ] Resources are cleaned up on error

## Security

- [ ] User input is validated
- [ ] No SQL string concatenation
- [ ] Output is sanitized (XSS prevention)
- [ ] No secrets in code
- [ ] Permissions are checked

## Performance

- [ ] No N+1 queries
- [ ] No expensive ops in loops
- [ ] Resources are released
- [ ] Caching considered for slow operations

## Testing

- [ ] Core logic has unit tests
- [ ] Edge cases are tested
- [ ] Error paths are tested
- [ ] Tests are independent
- [ ] Test names describe scenarios

## Documentation

- [ ] Complex logic is commented
- [ ] Public APIs have JSDoc
- [ ] README updated if needed
- [ ] Breaking changes documented

## React Specific

- [ ] No unnecessary re-renders
- [ ] useEffect dependencies correct
- [ ] Keys for lists are stable
- [ ] State is minimal
- [ ] Side effects in useEffect only

## TypeScript Specific

- [ ] No `any` type (use `unknown`)
- [ ] Union types properly narrowed
- [ ] Optional properties handled
- [ ] Type assertions justified
- [ ] Generics used appropriately

## API Endpoints

- [ ] Input validated
- [ ] Proper HTTP status codes
- [ ] Error responses are consistent
- [ ] Rate limiting considered
- [ ] Authentication required where needed

## Database

- [ ] Migrations are reversible
- [ ] Indexes for common queries
- [ ] Transactions where needed
- [ ] No sensitive data logged
- [ ] Constraints enforce data integrity

# rainforest branch

## Purpose

Manages test branches for parallel test development. Branches allow teams to edit and validate test changes in isolation before merging them into the main test suite, preventing unstable tests from affecting production test runs.

## What Are Rainforest Branches

Rainforest branches are a version control system specifically for tests, separate from and independent of Git branches. Each branch acts as an isolated container where test modifications can be made without affecting the main test suite.

**Key differences from Git branches:**

| Aspect | Rainforest Branches | Git Branches |
|--------|---------------------|--------------|
| Origin | Can only be created from Main | Can branch from any branch |
| Merging | Manual human-triggered only | Can be automated |
| Scope | Tests and their steps only | Any file content |
| Conflict resolution | Pick Main or Pick Branch per test | Line-level merge with manual resolution |
| Rebasing | Auto-rebase keeps unmodified tests current | Manual rebase required |

**What you CAN modify in a branch:**
- Test actions and steps
- Enable/disable test status
- Draft mode settings
- Internal notes
- Delete tests

**What you CANNOT modify in a branch:**
- Priority
- Tags
- Features
- Run groups
- Platforms
- Test owner
- Delay settings

## When to Use

- **Feature development**: When code changes will cause visual differences that break existing tests
- **Test experimentation**: Trying out test modifications before committing to them
- **Parallel test development**: Multiple team members working on different test changes simultaneously
- **Pre-release test updates**: Preparing test changes that should only go live when the corresponding code releases

## When NOT to Use

- **Minor test fixes**: If the change is small and low-risk, edit Main directly
- **Metadata-only changes**: Tags, priority, features, and run groups cannot be modified in branches
- **Urgent production fixes**: Branch workflow adds overhead; for critical fixes, edit Main

## Subcommands

### branch new

Creates a new branch from Main.

```
rainforest branch new <branch-name>
```

Branch names should reflect the experiment, feature, or fix being developed. Consider matching your Git branch name when test changes align with code changes.

**Requirements:**
- Branch name cannot be blank
- Branch name must be unique

### branch merge

Merges an existing branch into the Main branch. Takes a snapshot of the latest version of each test in the branch and applies those changes to Main.

```
rainforest branch merge <branch-name>
```

**Important:** Only merge after the corresponding code feature has been released. Merging test changes before the code is live will cause Main tests to fail.

### branch delete

Removes a branch and discards all its changes.

```
rainforest branch delete <branch-name>
```

Use this when:
- Changes are no longer needed
- The feature was abandoned
- You want to start fresh with new test modifications

## Branch Workflow

The typical workflow follows this sequence:

1. **Create branch**: `rainforest branch new feature-xyz`
2. **Upload tests to branch**: `rainforest upload --branch feature-xyz`
3. **Run tests on branch**: `rainforest run all --branch feature-xyz`
4. **Iterate**: Modify tests, upload, and run until tests pass
5. **Review changes**: Use the Rainforest UI to compare branch vs Main
6. **Deploy code**: Release the corresponding code changes
7. **Merge branch**: `rainforest branch merge feature-xyz`
8. **Clean up**: `rainforest branch delete feature-xyz` (optional, as merge preserves the branch)

## Integration with Other Commands

### Using --branch with upload

Upload tests to a specific branch instead of Main:

```
rainforest upload --branch <branch-name> [path/to/file.rfml]
```

All uploaded tests will be modified only in the specified branch. Main remains unchanged.

### Using --branch with run

Execute tests using the branch version:

```
rainforest run all --branch <branch-name>
rainforest run <test_id> --branch <branch-name>
```

Tests from the specified branch are used. Tests not modified in the branch automatically use their Main version (due to auto-rebase).

## Conflict Resolution

Merge conflicts occur when both Main and your branch have modified the same test since the branch was created.

**Resolution options:**

| Option | Effect |
|--------|--------|
| Pick Main | Discard branch changes, keep Main's version |
| Pick Branch | Replace Main's version with branch changes |

**Auto-rebase behavior:** Rainforest automatically updates your branch with changes others made to tests you have not modified. This reduces conflicts when merging and ensures your branch always has the latest unmodified test versions.

**After resolving conflicts:** If you chose "Pick Main" but still need some of your changes, you must manually edit the test again to reapply them.

## Best Practices

- **Keep branches short-lived**: Create branches frequently for each feature and merge quickly to minimize divergence
- **Match naming conventions**: When test changes align with code changes, use the same branch name as your Git branch
- **Merge RQA branch first**: In CI/CD workflows, merge the Rainforest branch before merging the code PR to ensure tests are ready
- **Review before merging**: Always use the diff comparison tool in the Rainforest UI to verify changes before merging

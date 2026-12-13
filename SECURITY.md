# Reporting a security concern

Executable checks run with your local permissions. Inspect the checkout before running them, including the commands in skill documents. Both proof runners execute commands from those documents. Test proposed changes with synthetic data in a disposable workspace without credentials.

## Contact

Use GitHub’s private reporting option if it is available on the [security page](https://github.com/Island-Dev-Crew/uncle-bob-skills/security). Otherwise email [Island Development Crew](mailto:hello@islanddevcrew.com?subject=Uncle%20Bob%20Skills%20private%20report) to request a private channel. Send only the affected revision, the general risk and a way to reach you in that first message. Keep sensitive details out of public issues and pull requests.

After agreeing on a private channel, include the skill or script, platform, preconditions, expected behavior and a minimal harmless example. Replace secrets, local paths and customer records with synthetic values. Never send credentials or private keys.

Report cases where a checker issues a verdict after a fault, a command runs outside the intended scope, private information appears in a report, or release files disagree with their recorded identity. Include the exact tag or commit so maintainers can reproduce the behavior.

See the [release history](https://github.com/Island-Dev-Crew/uncle-bob-skills/releases) for published corrections. Use [contributing guidance](CONTRIBUTING.md) for routine bugs and documentation fixes.

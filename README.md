# Bodega
A kata designed to practice refactoring legacy Python code into a modern,
well-structured FastAPI application.

## Scenario
You have been assigned to a fictional legacy project called "Bodega,"
a simple inventory management API.
The original developers were well-intentioned but inexperienced with
modern Python web frameworks.
They built the entire application in a single file (`main.py`),
tightly coupling the database, business logic, and routing.

Untangle this mess, establish a testing safety net,
and implement a new feature (discounts and sales reporting)
without breaking existing functionality.

## Development
Local development requirements:
 - Python >= 3.12
 - python3-venv
 - make

 Python requirements:
 - fastapi
 - uvicorn
 - sqlalchemy
 - pydantic

Current branches:
- `master`: start here.
- `final`: a finished implementation example.
- `ref/1-dev-tools`: establishing a e2e test safety net.
- `ref/2-inject-database`: code refactor without breaking tests.
- `feature/3-sale-discount`: implementing the new feature.
- `ref/4-cleanup`: general code cleanup.

1. Clone the repo.
```bash
git clone https://github.com/PedroANeves/Bodega.git
cd bodega
git switch master
```

2. Read the markdowns.
- [Bodega-README.md](./Bodega-README.md) acts as the project readme.
- [TICKET.md](./TICKET.md) is the ticket you need to implement (Requested by a PO).
- [PLAN.md](./PLAN.md) are the comments from your tech-lead.

3. Happy Codding.

## Contributing
Pull requests are welcome. For major changes, please open an issue first to
discuss what you would like to change.

## License
[MIT](./LICENCE)


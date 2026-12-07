# Entry point hints by framework

Identify the stack from marker files at the root (`*.csproj`, `package.json`, `pom.xml`, `go.mod`, `composer.json`, `pyproject.toml`...), then look for the starting point per the table. These are hints for where to start, not evidence; always open the file to confirm.

| Stack | Screen / API | Job, consumer, event | Data access |
|---|---|---|---|
| ASP.NET MVC / Web API | `Controllers/*Controller.cs`, attributes `[Route]`, `[Http*]`; views `Views/<Controller>/*.cshtml` | `IHostedService`, `BackgroundService`, Hangfire `RecurringJob`, Quartz `IJob`, MassTransit `IConsumer<T>` | `DbContext`, repository, Dapper, stored procedure (`CommandType.StoredProcedure`) |
| ASP.NET Core Minimal API | `app.Map*` in `Program.cs` | same as above | same as above |
| Node.js (Express, NestJS, Fastify) | `router.get/post`, `app.use`, decorators `@Controller`, `@Get` | `@Cron`, BullMQ `Worker`, `@EventPattern`, `@MessagePattern` | Prisma, TypeORM, Sequelize, Mongoose |
| Next.js / React | `app/**/page.tsx`, `pages/**`, `app/api/**/route.ts`; form `onSubmit` | — | API calls via `fetch`/axios, server actions |
| Java Spring | `@RestController`, `@RequestMapping`, `@GetMapping` | `@Scheduled`, `@KafkaListener`, `@RabbitListener` | `JpaRepository`, `@Query`, MyBatis mapper |
| PHP Laravel | `routes/web.php`, `routes/api.php` → controller | `app/Console/Kernel.php`, `app/Jobs`, listeners | Eloquent model, `DB::` |
| Python (Django, FastAPI, Flask) | `urls.py`, `@app.get`, `@router.post`, `@app.route` | Celery `@shared_task`, APScheduler | Django ORM, SQLAlchemy |
| Go | `http.HandleFunc`, `gin`/`echo`/`chi` router | goroutine workers, Kafka/NATS consumers | `database/sql`, GORM, sqlc |

When the user gives only a feature name: search business keywords in route names, screen names, display strings and localization resources (`*.resx`, `i18n/*.json`), then trace back to the controller or handler.

# Resume content model

The public pages are localized views of structured Django records. A shared track record selects the software or mechanical content; every record can be entered in English and Persian.

```mermaid
erDiagram
    ResumeTrackProfile ||--o{ AboutProfile : has
    ResumeTrackProfile ||--o{ SectionTitles : labels
    ResumeTrackProfile ||--o{ WorkExperience : includes
    ResumeTrackProfile ||--o{ EducationRecord : includes
    ResumeTrackProfile ||--o{ SkillCategory : groups
    ResumeTrackProfile ||--o| ContactProfile : links
    SkillCategory ||--o{ Skill : contains
    BilingualResumeEntry <|-- WorkExperience : inherited_fields
    BilingualResumeEntry <|-- EducationRecord : inherited_fields
```

## Why it is structured this way

- `ResumeTrackProfile` is the relational parent for each resume track and keeps the English and Persian track names together.
- `BilingualResumeEntry` is an abstract OOP base class. It holds translated titles and descriptions, date ranges, ordering, and active state. Django copies those fields into the two concrete tables; it does not create a redundant base table.
- `WorkExperience` adds company fields. `EducationRecord` adds institution fields.
- `SkillCategory` has a foreign key to a resume track. `Skill` has a foreign key to its category, so skills can be grouped and reordered without duplicating track names on every skill.
- `AboutProfile`, `SectionTitles`, and `ContactProfile` hold track-specific details and localized labels.

## Add content

1. Run `py manage.py migrate` after pulling code updates.
2. In `/admin/`, create or edit a resume track, then add its about profile, section labels, experience, education, skill categories and skills, and contact links.
3. Keep translations in the `_en` and `_fa` fields. `BilingualResumeEntry.localized(field, lang)` selects the right translated value for experience and education records.
4. For another kind of dated resume entry, subclass `BilingualResumeEntry` and add only fields unique to that entry. Then create a Django migration and connect the model to the view and template.

When a schema field changes, add a migration. The existing migration chain renames the section-title fields and converts track strings to foreign keys while retaining their stored values.

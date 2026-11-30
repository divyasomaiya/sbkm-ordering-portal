# Acceptance checklist on your PC

- Start using START-SBKM.cmd; confirm no fatal errors, generated owner login visible.
- Open localhost:8787; homepage/logo/art load; category cards, search, mobile/tablet/desktop sizes, keyboard navigation and no overflow.
- Search kaju / badam / मसाला / કાજુ; choose two distinct cashew grades and pack sizes; edit cart, change quantity, reload, ensure independent lines survive.
- Guest checkout requires name and Indian-format mobile; Company required for B2B; blank price hidden and no payment; successful order reference only after database write.
- Verify one order in staff workspace; try a wrong password; staff viewer cannot edit. Create second staff user and test permissions.
- Download and inspect PDF in viewer; confirm items, weight, original and revised details. Use fictional test records only.
- Propose a revision in staff panel, accept/reject using customer tracking. Verify original quantities remain. Test stale edit in two browser tabs.
- Create a product/variant; toggle availability; enter test price, verify hidden mode API excludes price and public mode displays price. Switch back to hidden. Test CSV preview, invalid SKU, stale preview, upload compressed image.
- Configure authorized test WhatsApp number and test modes without sending any real messages. No API or SIM is needed to demonstrate the website-only workflow.
- Backup, restart and check saved orders. Test restore separately.
- Only after local QA, follow CLOUD-DEPLOYMENT.md for isolated online demo. No real orders until production checklist complete.

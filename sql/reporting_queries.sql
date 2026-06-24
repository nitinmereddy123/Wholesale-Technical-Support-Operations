-- 1. Total tickets by status
SELECT 
    status,
    COUNT(*) AS total_tickets
FROM incidents
GROUP BY status
ORDER BY total_tickets DESC;


-- 2. Tickets by priority
SELECT 
    priority,
    COUNT(*) AS total_tickets
FROM incidents
GROUP BY priority
ORDER BY total_tickets DESC;


-- 3. SLA performance report
SELECT 
    sla_status,
    COUNT(*) AS ticket_count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM incidents), 2) AS percentage
FROM incidents
GROUP BY sla_status;


-- 4. Tickets by issue category
SELECT 
    issue_category,
    COUNT(*) AS total_issues
FROM incidents
GROUP BY issue_category
ORDER BY total_issues DESC;


-- 5. Tickets by user type
SELECT 
    user_type,
    COUNT(*) AS total_tickets
FROM incidents
GROUP BY user_type
ORDER BY total_tickets DESC;


-- 6. Vendor escalated tickets
SELECT 
    issue_category,
    COUNT(*) AS vendor_escalations
FROM incidents
WHERE vendor_involved = 'Yes'
GROUP BY issue_category
ORDER BY vendor_escalations DESC;


-- 7. Average customer satisfaction by issue category
SELECT 
    issue_category,
    ROUND(AVG(customer_satisfaction), 2) AS avg_customer_satisfaction
FROM incidents
WHERE customer_satisfaction IS NOT NULL
GROUP BY issue_category
ORDER BY avg_customer_satisfaction DESC;


-- 8. SLA breaches by priority
SELECT 
    priority,
    COUNT(*) AS breached_tickets
FROM incidents
WHERE sla_status = 'Breached'
GROUP BY priority
ORDER BY breached_tickets DESC;


-- 9. Open and in-progress tickets
SELECT 
    ticket_id,
    user_type,
    user_name,
    issue_category,
    priority,
    status,
    assigned_team,
    sla_due_date
FROM incidents
WHERE status IN ('Open', 'In Progress', 'Escalated')
ORDER BY sla_due_date ASC;


-- 10. Knowledge base usage report
SELECT 
    kb_article_used,
    COUNT(*) AS usage_count
FROM incidents
WHERE kb_article_used IS NOT NULL
GROUP BY kb_article_used
ORDER BY usage_count DESC;
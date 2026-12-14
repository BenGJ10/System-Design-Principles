"""Diagrams for Introduction/ (chapter 1)."""
from gen import Diagram

CHAPTER_DIR = "Introduction"


def build(OUT):
    _build(OUT)
    import introduction_basics
    introduction_basics.build(OUT)


def _build(OUT):

    # 1. The building blocks of a typical web system
    d = Diagram("building-blocks", "Anatomy of a typical web system",
                960, 500, "Most designs in this guide are a remix of these blocks.")
    d.node("users", "users", 40, 210, "Users")
    d.node("dns", "route53", 220, 80, "DNS\n(Route 53)")
    d.node("cdn", "cloudfront", 220, 360, "CDN\n(CloudFront)")
    d.node("lb", "elb", 220, 210, "Load balancer")
    d.group("asg", "asg", 360, 120, 200, 260, "App tier (stateless)")
    d.node("app1", "ec2", 432, 160, "App server 1")
    d.node("app2", "ec2", 432, 270, "App server 2")
    d.node("cache", "elasticache", 680, 80, "Cache\n(Redis)")
    d.node("db", "rds", 680, 210, "Primary DB")
    d.node("replica", "rds", 850, 210, "Read replica")
    d.node("queue", "sqs", 680, 360, "Message queue")
    d.node("worker", "lambda", 850, 360, "Async workers")
    d.edge("users", "dns", "1. resolve name")
    d.edge("users", "lb", "2. HTTPS")
    d.edge("users", "cdn", "static files")
    d.edge("lb", "app1")
    d.edge("lb", "app2")
    d.edge("asg", "cache", "read-through")
    d.edge("asg", "db", "reads/writes")
    d.edge("db", "replica", "replicate", dashed=True)
    d.edge("asg", "queue", "slow jobs")
    d.edge("queue", "worker")
    d.write(OUT)

    # 2. Vertical scaling
    d = Diagram("vertical-scaling", "Vertical scaling (scale up)", 900, 400,
                "Same single machine, more CPU / RAM. Simple, but there is a ceiling and it is still one box.")
    d.group("before", "panel", 30, 80, 360, 270, "Before")
    d.node("u1", "users", 70, 180, "Users")
    d.node("s1", "ec2", 260, 180, "EC2 t3.medium\n2 vCPU · 4 GiB")
    d.group("after", "panel", 510, 80, 360, 270, "After")
    d.node("u2", "users", 550, 180, "Users")
    d.node("s2", "ec2", 720, 160, "EC2 m5.4xlarge\n16 vCPU · 64 GiB", size=96)
    d.edge("u1", "s1")
    d.edge("u2", "s2")
    d.edge("before", "after", "resize the\ninstance", color="#ED7100")
    d.note(450, 380, "Downtime while resizing · hard upper limit · still a single point of failure",
           color="#B0084D", anchor="middle")
    d.write(OUT)

    # 3. Horizontal scaling
    d = Diagram("horizontal-scaling", "Horizontal scaling (scale out)", 860, 440,
                "Add more identical machines behind a load balancer. Needs stateless servers.")
    d.node("users", "users", 40, 200, "Users")
    d.node("lb", "elb", 200, 200, "Load balancer")
    d.group("asg", "asg", 340, 70, 220, 340, "Auto Scaling group (min 2, max 10)")
    d.node("a", "ec2", 422, 100, "EC2 #1")
    d.node("b", "ec2", 422, 200, "EC2 #2")
    d.node("c", "ec2", 422, 300, "EC2 #N")
    d.node("db", "rds", 700, 200, "Shared database")
    d.edge("users", "lb")
    for s in "abc":
        d.edge("lb", s)
        d.edge(s, "db")
    d.write(OUT)

    # 4. Monolith vs microservices
    d = Diagram("monolith-vs-microservices", "Monolith vs Microservices", 1000, 540,
                "Same features. One deployable unit and one database, or many small services that each own their data.")
    d.group("mono", "panel", 30, 80, 330, 430, "Monolith")
    d.node("mu", "users", 167, 120, "Users")
    d.node("mapp", "ec2", 155, 240, "One app\nUI · Users · Orders · Payments", size=80)
    d.node("mdb", "rds", 167, 400, "One shared DB")
    d.edge("mu", "mapp")
    d.edge("mapp", "mdb")
    d.group("micro", "panel", 400, 80, 570, 430, "Microservices")
    d.node("xu", "users", 657, 105, "Users")
    d.node("gw", "apigw", 657, 200, "API Gateway")
    d.node("s1", "ec2", 480, 300, "User service")
    d.node("s2", "ec2", 657, 300, "Order service")
    d.node("s3", "lambda", 834, 300, "Payment service")
    d.node("d1", "rds", 480, 415, "Users DB (SQL)")
    d.node("d2", "dynamodb", 657, 415, "Orders DB (NoSQL)")
    d.node("d3", "rds", 834, 415, "Payments DB")
    d.edge("xu", "gw")
    d.edge("gw", "s1")
    d.edge("gw", "s2")
    d.edge("gw", "s3")
    d.edge("s1", "d1")
    d.edge("s2", "d2")
    d.edge("s3", "d3")
    d.edge("s2", "s3", "event", dashed=True)
    d.write(OUT)

    # 5. High availability across availability zones
    d = Diagram("high-availability-multi-az", "High availability across two Availability Zones", 920, 640,
                "Lose a server or a whole data centre (AZ) and users keep being served.")
    d.node("users", "users", 432, 70, "Users")
    d.group("region", "region", 30, 160, 860, 450, "Region (e.g. ap-south-1, Mumbai)")
    d.node("lb", "elb", 432, 195, "Load balancer\n(health checks)")
    d.group("aza", "az", 60, 300, 370, 290, "Availability Zone A")
    d.group("azb", "az", 490, 300, 370, 290, "Availability Zone B")
    d.node("a1", "ec2", 120, 340, "App 1")
    d.node("a2", "ec2", 300, 340, "App 2")
    d.node("b1", "ec2", 550, 340, "App 3")
    d.node("b2", "ec2", 730, 340, "App 4")
    d.node("pdb", "rds", 210, 490, "DB primary")
    d.node("sdb", "rds", 640, 490, "DB standby")
    d.edge("users", "lb")
    for s in ("a1", "a2", "b1", "b2"):
        d.edge("lb", s)
    d.edge("a1", "pdb")
    d.edge("a2", "pdb")
    d.edge("azb", "pdb", "writes")
    d.edge("pdb", "sdb", "sync replication\n(auto failover)", dashed=True)
    d.write(OUT)

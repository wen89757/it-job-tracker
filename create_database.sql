-- MySQL数据库创建脚本
-- 用户名: root
-- 密码: 132132132m

-- 创建数据库
CREATE DATABASE IF NOT EXISTS it_jobs CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- 使用创建的数据库
USE it_jobs;

-- 创建岗位表
CREATE TABLE IF NOT EXISTS job (
    id INT AUTO_INCREMENT PRIMARY KEY,
    company_name VARCHAR(100) NOT NULL COMMENT '企业名称',
    position_name VARCHAR(100) NOT NULL COMMENT '岗位名称',
    salary VARCHAR(50) NOT NULL COMMENT '薪资',
    requirements TEXT NOT NULL COMMENT '具体要求',
    location VARCHAR(100) COMMENT '工作地点',
    posted_date DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '添加时间',
    status VARCHAR(20) DEFAULT '未投递' COMMENT '状态: 未投递、已投递、面试中、已录用、已拒绝'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 添加索引以提高查询性能
CREATE INDEX idx_company_name ON job(company_name);
CREATE INDEX idx_position_name ON job(position_name);
CREATE INDEX idx_status ON job(status);

-- 插入一些示例数据（可选）
INSERT INTO job (company_name, position_name, salary, requirements, location, status) VALUES
('腾讯科技', '软件工程师', '25k-35k', '本科及以上学历，3年以上相关工作经验，熟悉Java或Go语言开发', '深圳', '面试中'),
('阿里巴巴', '前端开发工程师', '20k-30k', '熟悉Vue、React等前端框架，有良好的UI/UX感知能力', '杭州', '已投递'),
('字节跳动', '数据分析师', '22k-32k', '熟悉SQL、Python，有大数据分析经验，统计学背景优先', '北京', '未投递'),
('百度', '算法工程师', '30k-40k', '硕士及以上学历，机器学习、深度学习相关经验，发表过相关论文优先', '北京', '已拒绝'),
('美团', '测试工程师', '18k-28k', '熟悉自动化测试工具，有持续集成/持续部署经验', '北京', '已录用');

-- 提示信息
SELECT '数据库和表创建成功！' AS message;
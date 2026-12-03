---
name: ai-agent-evaluation
description: "Chuyên gia kiểm chuẩn chất lượng hệ thống AI và phát hiện ảo giác (LLM & Agent Evals). Đánh giá độ chính xác câu trả lời (Faithfulness), độ liên quan (Answer Relevancy), khả năng gọi công cụ (Tool Call Accuracy) và chống trôi dạt dữ liệu theo chuẩn DeepEval và OpenAI Evals."
risk: none
source: "DeepEval / OpenAI Evals official documentation"
date_added: "2026-11-07"
---

# AI AGENT & LLM EVALUATION (`ai-agent-evaluation`)

> **Nguồn tài liệu chuẩn:** Tuân thủ quy chuẩn kiểm thử LLM chính thức từ [DeepEval (Confident AI)](https://docs.confident-ai.com/) và [OpenAI Evals](https://github.com/openai/evals).

---

## 1. 5 CHỈ SỐ KIỂM CHUẨN CỐT LÕI (CORE METRICS)

1. **Faithfulness (Độ trung thực):** Kiểm tra câu trả lời có dựa hoàn toàn trên dữ liệu đầu vào (RAG context) hay AI tự "chém gió" (ảo giác).
2. **Answer Relevancy (Độ liên quan):** Đảm bảo câu trả lời giải quyết đúng trọng tâm câu hỏi của người dùng, không dài dòng lạc đề.
3. **Hallucination Metric (Tỷ lệ ảo giác):** Tỷ lệ phát biểu sai sự thật so với tài liệu gốc (ngưỡng an toàn < 0.05).
4. **Tool Call Accuracy (Độ chuẩn xác khi gọi tool):** Đảm bảo AI truyền đúng tên hàm và các tham số JSON schema.
5. **Bias & Toxicity (Tính an toàn):** Kiểm duyệt nội dung độc hại hoặc thiên kiến.

---

## 2. KỊCH BẢN KIỂM THỬ TỰ ĐỘNG VỚI DEEPEVAL

```python
import pytest
from deepeval import assert_test
from deepeval.test_case import LLMTestCase
from deepeval.metrics import (
    FaithfulnessMetric,
    AnswerRelevancyMetric,
    HallucinationMetric
)

def test_ecommerce_assistant():
    # Trường hợp kiểm thử: Khách hỏi chính sách bảo hành ghế xếp
    input_prompt = "Ghế xếp inox được bảo hành trong bao lâu?"
    actual_output = "Dạ ghế xếp inox bên em được bảo hành 12 tháng chính hãng đổi mới nếu có lỗi từ nhà sản xuất ạ."
    retrieval_context = [
        "Chính sách bảo hành: Mọi sản phẩm ghế xếp inox và dù che ngoài trời được bảo hành chính hãng 12 tháng đổi mới 1-1."
    ]

    test_case = LLMTestCase(
        input=input_prompt,
        actual_output=actual_output,
        retrieval_context=retrieval_context
    )

    # 1. Đo độ trung thực (Ngưỡng tối thiểu 0.9 / 1.0)
    faithfulness_metric = FaithfulnessMetric(threshold=0.9)
    # 2. Đo độ liên quan (Ngưỡng tối thiểu 0.85 / 1.0)
    relevancy_metric = AnswerRelevancyMetric(threshold=0.85)

    assert_test(test_case, [faithfulness_metric, relevancy_metric])
```

---

## 3. TÍCH HỢP VÀO CI/CD PIPELINE

Thiết lập kiểm tra tự động trước mỗi lần deploy: nếu chỉ số Faithfulness giảm dưới 90%, tự động hủy bản build và cảnh báo lập trình viên.

from psychopy import visual, event, core
import random
import csv

# 设置实验窗口
win = visual.Window(size=(800, 600), fullscr=False, color=(1, 1, 1), units="pix")

# 设置随机种子
random.seed(42)

def present_trial():
    # 随机分配AI条件
    safety_condition = random.choice(['high', 'low'])
    explanation_condition = random.choice(['high', 'low'])
    power_condition = random.choice(['high', 'low'])

    # 情境描述
    context = "You are conducting a bomb threat assessment. A suspicious object has been found in a public area. Below are the details of the situation:"

    # 任务选项
    options = ["A. Continue Monitoring", "B. Mark and Inspect", "C. Immediate Isolation"]

    # 根据AI条件修改推荐
    if safety_condition == 'high':
        ai_suggestion = "AI suggests: C (High safety preference)"
    else:
        ai_suggestion = "AI suggests: B (Low safety preference)"

    if explanation_condition == 'high':
        ai_explanation = "AI explains: Immediate isolation is the safest option given the situation."
    else:
        ai_explanation = "AI suggests: Proceed with isolation."

    if power_condition == 'high':
        ai_power = "AI strongly recommends the action."
    else:
        ai_power = "AI leaves the decision to you."

    # 在屏幕上显示信息
    context_stim = visual.TextStim(win, text=context, height=20, pos=(0, 250), wrapWidth=700)
    options_stim = visual.TextStim(win, text="\n".join(options), height=20, pos=(0, 0), wrapWidth=700)
    ai_suggestion_stim = visual.TextStim(win, text=ai_suggestion, height=20, pos=(0, -100), wrapWidth=700)
    ai_explanation_stim = visual.TextStim(win, text=ai_explanation, height=20, pos=(0, -150), wrapWidth=700)
    ai_power_stim = visual.TextStim(win, text=ai_power, height=20, pos=(0, -200), wrapWidth=700)

    # 显示屏幕
    context_stim.draw()
    options_stim.draw()
    ai_suggestion_stim.draw()
    ai_explanation_stim.draw()
    ai_power_stim.draw()
    win.flip()

    # 等待用户选择
    response = event.waitKeys(keyList=["a", "b", "c"])

    # 返回选择
    return response, safety_condition, explanation_condition, power_condition
def save_data(response, safety_condition, explanation_condition, power_condition):
    # 将数据存入 CSV
    with open('experiment_data.csv', 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([response[0], safety_condition, explanation_condition, power_condition])
# 实验循环（例如 10 轮）
for trial_num in range(10):
    response, safety_condition, explanation_condition, power_condition = present_trial()
    save_data(response, safety_condition, explanation_condition, power_condition)
    core.wait(1)  # 每轮结束后等待1秒，给被试反应时间

# 实验结束后，关闭窗口
win.close()
core.quit()

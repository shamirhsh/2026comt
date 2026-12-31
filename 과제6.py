# 과제 점수 자동화 평가 알고리즘
def submit_assignment(on_time, late_min, has_comment, penalty):
    score = 100						# 기본점수를 100점으로 설정
    if on_time == True:
        score = score				# 정시 제출(True) 시 감점 X
    else:							# 지각 제출인 경우 case 분류
        if late_min <= 10:
            score = score - 10		# 10분 이하 지각 제출 시 10점 감점
        elif late_min <= 20:
            score = score - 15		# 20분 이하 지각 제출 시 15점 감점
        elif late_min <= 30:
            score = score - 20		# 30분 이하 지각 제출 시 20점 감점
        else:
            score = score - 30		# 30분 초과 지각 제출 시 30점 감점
    
    if has_comment == True:
        score = score				# 주석 작성(True) 시 감점 X
    else:
        score = score - 10			# 주석 미작성(False) 시 10점 감점
    
    if penalty >= 10:
        penalty = 10				# penalty의 최대를 10점으로 제한
    else:
        penalty = penalty			# 그 외 penalty는 입력한 점수대로 설정
    score = score - penalty			# 입력한 penalty만큼 감점
    
    if score >= 90:
        return 'A'					# 최종 점수 90점 이상 시 A
    elif score >= 80:
        return 'B'					# 최종 점수 80점 이상 시 B
    elif score >= 70:
        return 'C'					# 최종 점수 70점 이상 시 C
    elif score >= 60:
        return 'D'					# 최종 점수 60점 이상 시 D
    else:
        return 'F'					# 그 외 점수는 F

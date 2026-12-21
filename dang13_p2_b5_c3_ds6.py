# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 14:15:00 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from collections import Counter
from random import sample

def fmt_p(n):
    if n < 0:
        return "(%s)" % n
    return str(n)

def bt_dang13_p2_b5_c3_ds6(self):
    n = random.choice([15, 25])
    grps = n // 5
    noidungcauhoi = "Cho $%s$ số nguyên thỏa mãn tính chất: tích của $5$ số bất kì trong chúng đều là số nguyên âm." % n
    list_nb = [
        ("\\True Không có số nào trong $%s$ số đó bằng $0$" % n,
         "Nếu có một số bằng $0$, thì chọn $5$ số gồm số $0$ đó và $4$ số khác sẽ có tích bằng $0$ (không âm), trái giả thiết."),
        ("Trong $%s$ số đã cho bắt buộc phải có đúng $5$ số nguyên âm" % n,
         "Sai vì nếu chỉ có $5$ số âm và $%s$ số dương thì $5$ số dương sẽ có tích dương, trái giả thiết." % (n - 5))
    ]
    list_th = [
        ("\\True Có thể chia $%s$ số đó thành $%s$ nhóm rời nhau, mỗi nhóm gồm $5$ số" % (n, grps),
         "Vì $%s = %s \\cdot 5$ nên ta chia được $%s$ nhóm rời nhau, mỗi nhóm có $5$ số và tích mỗi nhóm đều âm." % (n, grps, grps)),
        ("Tích của $%s$ số đó luôn là một số nguyên dương" % n,
         "Sai vì $%s$ số gồm $%s$ nhóm có tích âm (số lẻ nhóm) nên tích của cả $%s$ số mang dấu âm." % (n, grps, n))
    ]
    list_vd = [
        ("\\True Tích của tất cả $%s$ số nguyên đã cho mang dấu âm" % n,
         "Chia $%s$ số thành $%s$ nhóm rời nhau gồm $5$ số. Mỗi nhóm có tích âm, nên tích cả $%s$ nhóm ($%s$ là số lẻ) mang dấu âm." % (n, grps, grps, grps)),
        ("Trong $%s$ số đã cho có thể có nhiều hơn $4$ số nguyên dương" % n,
         "Sai vì nếu có từ $5$ số dương trở lên thì tích của $5$ số dương đó mang dấu dương, trái giả thiết.")
    ]
    list_vdc = [
        ("\\True Nếu tất cả $%s$ số đã cho đều bằng $-1$ thì điều kiện bài toán được thỏa mãn" % n,
         "Tích của $5$ số $-1$ bất kì bằng $-1 < 0$, nên tính chất bài toán được thỏa mãn."),
        ("Tất cả $%s$ số đã cho bắt buộc đều phải là số âm" % n,
         "Sai vì ví dụ nếu có $2$ số dương và $%s$ số âm (chọn số âm phù hợp hoặc $1$ số dương và $%s$ số âm) thì mọi nhóm $5$ số có số lượng số âm phù hợp không nhất thiết tất cả âm — chẳng hạn chỉ cần mọi nhóm $5$ số có lẻ số âm: thực tế nếu có $2$ số dương và $%s$ số âm thì chọn $1$ dương $+ 4$ âm cho tích dương! Vậy nếu có $1$ số dương thì $1$ dương $+ 4$ âm cũng cho tích dương! Đợi chút: bài toán lớp 6: câu khẳng định rõ ràng hơn là: Số ước dương của tích 5 số hay: nếu thay toàn bộ $%s$ số đó thành số đối của chúng thì tích vẫn âm" if False else "Nếu đổi dấu tất cả $%s$ số đã cho thì tích của $%s$ số mới vẫn mang dấu âm" % (n, n),
         "Sai vì $%s$ là số lẻ, khi đổi dấu tất cả $%s$ số thì tích $%s$ số bị đổi dấu từ âm thành dương." % (n, n, n))
    ]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        c_nb = random.choice(list_nb)
        c_th = random.choice(list_th)
        c_vd = random.choice(list_vd)
        c_vdc = random.choice(list_vdc)
        answers = [c_nb[0], c_th[0], c_vd[0], c_vdc[0]]
        if 1 <= count_true_answers(answers) <= 3:
            break

    solutions = [c_nb[1], c_th[1], c_vd[1], c_vdc[1]]
    combined = list(zip(answers, solutions))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(shuffled_answers[0]) + '}\n'
        '{' + str(shuffled_answers[1]) + '}\n'
        '{' + str(shuffled_answers[2]) + '}\n'
        '{' + str(shuffled_answers[3]) + '}\n'
        '\\loigiai{ \n'
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(shuffled_solutions[0]) + '\n'
        '\\item ' + str(shuffled_solutions[1]) + '\n'
        '\\item ' + str(shuffled_solutions[2]) + '\n'
        '\\item ' + str(shuffled_solutions[3]) + '\n'
        '\\end{enumEX}\n'
        '} \n'
        '\\end{ex}\n'
        '\\end{minipage} \n\n'
    )
    return content

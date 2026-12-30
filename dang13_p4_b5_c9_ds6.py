import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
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
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def _disjoint_pos_3(seq, ch):
    res = []
    i = 0
    while i <= len(seq) - 3:
        if seq[i] == ch and seq[i + 1] == ch and seq[i + 2] == ch:
            res.append((i + 1, i + 2, i + 3))
            i += 3
        else:
            i += 1
    return res

def bt_dang13_p4_b5_c9_ds6(self):
    while True:
        seq = [random.choice(['S', 'N']) for _ in range(20)]
        pos_n = _disjoint_pos_3(seq, 'N')
        pos_s = _disjoint_pos_3(seq, 'S')
        base_cnt = len(pos_n)
        best_gain = 0
        best_idx = -1
        best_new_pos = None
        for i in range(20):
            if seq[i] == 'S':
                cand = list(seq)
                cand[i] = 'N'
                np = _disjoint_pos_3(cand, 'N')
                gain = len(np) - base_cnt
                if gain > best_gain:
                    best_gain = gain
                    best_idx = i + 1
                    best_new_pos = np
        if len(pos_n) >= 1 and len(pos_s) >= 1 and best_gain >= 1:
            break
    p = random.choice([3, 4])
    q = random.choice([1, 2])
    score = p * len(pos_n) - q * len(pos_s)
    fmt_p = lambda ps: ', '.join('vị trí (%d; %d; %d)' % x for x in ps)
    noidungcauhoi = (
        'Tung một đồng xu cân đối liên tiếp $20$ lần ($S$: sấp, $N$: ngửa), thu được dãy kết quả theo thứ tự từ lượt $1$ đến lượt $20$:\\\\\n'
        '\\centerline{\\texttt{%s}}\n'
        'Quy ước từ trái sang phải (các cụm tách biệt, không chồng lấn lên nhau): mỗi cụm $3$ lần liên tiếp ra mặt Ngửa ($NNN$) được cộng $%d$ điểm; mỗi cụm $3$ lần liên tiếp ra mặt Sấp ($SSS$) bị trừ $%d$ điểm.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chỉ rõ vị trí các cụm $NNN$ và $SSS$ tách biệt trong dãy và tính tổng số điểm đạt được.\n'
        '\\item Nếu được phép đổi kết quả của đúng $1$ lượt từ $S$ thành $N$, ta có thể làm tăng số cụm $NNN$ tách biệt lên tối đa thêm bao nhiêu cụm? Hãy chỉ ra một vị trí đổi như vậy.\n'
        '\\end{enumEX}'
    ) % (' '.join(seq), p, q)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đếm từ trái sang phải theo các cụm tách biệt:\\\\\n'
        '- Các cụm $NNN$ gồm %s (có $%d$ cụm), được cộng $%d \\cdot %d = %d$ điểm.\\\\\n'
        '- Các cụm $SSS$ gồm %s (có $%d$ cụm), bị trừ $%d \\cdot %d = %d$ điểm.\\\\\n'
        'Tổng số điểm đạt được là: $%d - %d = %d$ (điểm).\n'
        '\\item Nếu đổi kết quả tại lượt thứ $%d$ từ $S$ thành $N$, các cụm $NNN$ mới thu được gồm %s (tổng cộng $%d$ cụm).\\\\\n'
        'Khi đó số cụm $NNN$ tăng thêm tối đa $%d$ cụm (từ $%d$ lên $%d$ cụm).\n'
        '\\end{enumEX}'
    ) % (
        fmt_p(pos_n), len(pos_n), len(pos_n), p, p * len(pos_n),
        fmt_p(pos_s), len(pos_s), len(pos_s), q, q * len(pos_s),
        p * len(pos_n), q * len(pos_s), score,
        best_idx, fmt_p(best_new_pos), len(best_new_pos),
        best_gain, base_cnt, len(best_new_pos)
    )
    return _p4_wrap(noidungcauhoi, loigiai)

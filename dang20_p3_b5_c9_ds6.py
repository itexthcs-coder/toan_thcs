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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def _count_disjoint_3(seq_list, ch):
    cnt = 0
    i = 0
    n = len(seq_list)
    while i <= n - 3:
        if seq_list[i] == ch and seq_list[i + 1] == ch and seq_list[i + 2] == ch:
            cnt += 1
            i += 3
        else:
            i += 1
    return cnt

def bt_dang20_p3_b5_c9_ds6(self):
    while True:
        p = random.choice([2, 3, 4])
        q = random.choice([1, 2, 3])
        if p == q:
            continue
        k = random.choice([10, 15, 20, 25, 50])
        mai = [random.choice(['S', 'N']) for _ in range(24)]
        linh = [random.choice(['S', 'N']) for _ in range(24)]
        mn, ms = _count_disjoint_3(mai, 'N'), _count_disjoint_3(mai, 'S')
        ln, ls = _count_disjoint_3(linh, 'N'), _count_disjoint_3(linh, 'S')
        sm = p * mn + q * ms
        sl = p * ln + q * ls
        diff = abs(sm - sl)
        ans = diff * k
        if mn >= 1 and ln >= 1 and diff >= 2 and 10 <= ans <= 999:
            break
    win_name = 'Mai' if sm > sl else 'Linh'
    m_str = ' '.join(mai)
    l_str = ' '.join(linh)
    noidungcauhoi = (
        'Mai và Linh cùng chơi trò gieo một đồng xu liên tiếp $24$ lần ($S$: sấp, $N$: ngửa) thu được kết quả như sau:\\\\\n'
        'Mai: \\texttt{%s}\\\\\n'
        'Linh: \\texttt{%s}\\\\\n'
        'Quy ước tính điểm từ trái sang phải (các cụm tách biệt, không chồng lấn): mỗi cụm $3$ lần liên tiếp ra mặt Ngửa ($NNN$) được $%d$ điểm; '
        'mỗi cụm $3$ lần liên tiếp ra mặt Sấp ($SSS$) được $%d$ điểm. '
        'Người nhiều điểm hơn sẽ thắng và nhận phần thưởng bằng hiệu số điểm giữa người thắng và người thua nhân với $%d$ nghìn đồng. '
        'Hỏi người thắng nhận được phần thưởng bao nhiêu nghìn đồng?'
    ) % (m_str, l_str, p, q, k)
    loigiai = (
        'Đếm từ trái sang phải các cụm tách biệt:\\\\\n'
        '- Mai có $%d$ cụm $NNN$ và $%d$ cụm $SSS$, đạt $%d \\cdot %d + %d \\cdot %d = %d$ (điểm).\\\\\n'
        '- Linh có $%d$ cụm $NNN$ và $%d$ cụm $SSS$, đạt $%d \\cdot %d + %d \\cdot %d = %d$ (điểm).\\\\\n'
        '%s thắng với hiệu số điểm là $|%d - %d| = %d$ (điểm).\\\\\n'
        'Phần thưởng người thắng nhận được là: $%d \\cdot %d = %d$ (nghìn đồng).'
    ) % (
        mn, ms, mn, p, ms, q, sm,
        ln, ls, ln, p, ls, q, sl,
        win_name, sm, sl, diff,
        diff, k, ans
    )
    return _p3_wrap(noidungcauhoi, str(ans), loigiai)

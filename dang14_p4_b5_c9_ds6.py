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
def bt_dang14_p4_b5_c9_ds6(self):
    while True:
        u_pool = [2, 3, 5, 7, 9]
        present = sorted(random.sample(u_pool, 3))
        absent = [v for v in u_pool if v not in present]
        a, b, c = present
        ka = random.randint(2, 5)
        kb = random.randint(2, 5)
        kc = random.randint(2, 5)
        if kb == kc:
            continue
        N = ka + kb + kc
        T = a * ka + b * kb + c * kc
        trials = list(present) + [random.choice(present) for _ in range(9)]
        random.shuffle(trials)
        # ensure all 3 values appear in the 12 trials
        if all(trials.count(v) >= 2 for v in present):
            break
    ab_miss = absent[0]
    rem_count = N - ka
    rem_sum = T - a * ka
    noidungcauhoi = (
        'Một hộp kín chứa $%d$ tấm thẻ giống nhau chỉ mang các số thuộc tập $\\{2; 3; 5; 7; 9\\}$. '
        'Thực hiện $12$ lần rút ngẫu nhiên $1$ thẻ rồi trả lại hộp, thu được dãy số: $%s$. '
        'Biết thêm rằng hộp chỉ chứa đúng các giá trị đã xuất hiện trong $12$ lần rút trên, trong đó có đúng $%d$ thẻ ghi số $%d$, và tổng tất cả các số ghi trên cả $%d$ tấm thẻ trong hộp bằng $%d$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Cho biết sự kiện “Rút được thẻ ghi số $%d$” có thể xảy ra trong thí nghiệm trên hay không? Giải thích.\n'
        '\\item Hãy xác định chính xác số lượng tấm thẻ ghi mỗi loại số trong hộp.\n'
        '\\end{enumEX}'
    ) % (N, '; '.join(str(x) for x in trials), ka, a, N, T, ab_miss)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Các giá trị xuất hiện trong $12$ lần rút là $%d; %d; %d$. Vì đề bài cho biết hộp chỉ chứa đúng các giá trị đã xuất hiện nên không có thẻ ghi số $%d$ trong hộp.\\\\\n'
        'Do đó sự kiện “Rút được thẻ ghi số $%d$” không thể xảy ra.\n'
        '\\item Hộp có $%d$ thẻ gồm các số $%d; %d; %d$, trong đó có $%d$ thẻ số $%d$ nên còn lại $%d - %d = %d$ thẻ mang hai số $%d$ và $%d$.\\\\\n'
        'Tổng các số trên $%d$ thẻ còn lại là: $%d - %d \\cdot %d = %d$.\\\\\n'
        'Nếu cả $%d$ thẻ đều là số $%d$ thì tổng là $%d \\cdot %d = %d$.\\\\\n'
        'Số thẻ ghi số $%d$ là: $(%d - %d) : (%d - %d) = %d$ (thẻ).\\\\\n'
        'Số thẻ ghi số $%d$ là: $%d - %d = %d$ (thẻ).\\\\\n'
        'Vậy trong hộp có $%d$ thẻ số $%d$, $%d$ thẻ số $%d$ và $%d$ thẻ số $%d$.\n'
        '\\end{enumEX}'
    ) % (
        a, b, c, ab_miss, ab_miss,
        N, a, b, c, ka, a, N, ka, rem_count, b, c,
        rem_count, T, a, ka, rem_sum,
        rem_count, b, b, rem_count, b * rem_count,
        c, rem_sum, b * rem_count, c, b, kc,
        b, rem_count, kc, kb,
        ka, a, kb, b, kc, c
    )
    return _p4_wrap(noidungcauhoi, loigiai)

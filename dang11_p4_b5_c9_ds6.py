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
def bt_dang11_p4_b5_c9_ds6(self):
    while True:
        s1 = sorted(random.sample(range(1, 7), 2))
        s2 = sorted(random.sample(range(1, 7), 2))
        if set(s1) == set(s2):
            continue
        p = random.choice([8, 10])
        q = random.choice([4, 5])
        d1 = [random.randint(1, 6) for _ in range(8)]
        d2 = [random.randint(1, 6) for _ in range(8)]
        h1 = sum(1 for v in d1 if v in s1)
        h2 = sum(1 for v in d2 if v in s2)
        sc1 = p * h1 - q * (8 - h1)
        sc2 = p * h2 - q * (8 - h2)
        # Ensure sc1 <= sc2 and h1 <= 6 so flipping >=1 miss of d1 lets sc1 > sc2 cleanly
        diff_needed = sc2 - sc1
        step_gain = p + q
        flips = (diff_needed // step_gain) + 1
        if sc1 <= sc2 and (8 - h1) >= flips >= 1:
            break
    noidungcauhoi = (
        'Hai dãy thử nghiệm $I$ và $II$ thực hiện gieo một con xúc xắc cân đối $8$ lần liên tiếp. '
        'Dãy $I$ chọn các số $\\{%d; %d\\}$, dãy $II$ chọn các số $\\{%d; %d\\}$. Quy ước: mỗi lần gieo được số thuộc tập đã chọn được cộng $%d$ điểm, ngược lại bị trừ $%d$ điểm. '
        'Kết quả $8$ lần gieo thu được:\\\\\n'
        'Dãy $I$: $%s$\\\\\n'
        'Dãy $II$: $%s$\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính tổng số điểm của mỗi dãy.\n'
        '\\item Sự kiện “Dãy $I$ đạt nhiều điểm hơn dãy $II$” có xảy ra không? Cần thay đổi kết quả của ít nhất bao nhiêu lượt chưa đạt điểm cộng ở dãy $I$ thành kết quả thuộc $\\{%d; %d\\}$ để sự kiện “Dãy $I$ thắng dãy $II$” xảy ra?\n'
        '\\end{enumEX}'
    ) % (
        s1[0], s1[1], s2[0], s2[1], p, q,
        '; '.join(str(x) for x in d1), '; '.join(str(x) for x in d2),
        s1[0], s1[1]
    )
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đếm số lần xuất hiện các số đã chọn:\\\\\n'
        '- Dãy $I$ có $%d$ lần ra mặt thuộc $\\{%d; %d\\}$ và $%d$ lần còn lại, nên tổng điểm là: $%d \\cdot %d - %d \\cdot %d = %d$ (điểm).\\\\\n'
        '- Dãy $II$ có $%d$ lần ra mặt thuộc $\\{%d; %d\\}$ và $%d$ lần còn lại, nên tổng điểm là: $%d \\cdot %d - %d \\cdot %d = %d$ (điểm).\n'
        '\\item Vì $%d \\le %d$ nên sự kiện “Dãy $I$ đạt nhiều điểm hơn dãy $II$” không xảy ra.\\\\\n'
        'Mỗi lần đổi một lượt bị trừ $%d$ điểm thành được cộng $%d$ điểm sẽ làm tổng điểm dãy $I$ tăng thêm $%d + %d = %d$ (điểm).\\\\\n'
        'Để điểm dãy $I$ lớn hơn $%d$, cần tăng ít nhất $%d$ điểm (hoặc hơn), tương ứng đổi tối thiểu $%d$ lượt ở dãy $I$ (khi đó điểm dãy $I$ thành $%d > %d$).\n'
        '\\end{enumEX}'
    ) % (
        h1, s1[0], s1[1], 8 - h1, h1, p, 8 - h1, q, sc1,
        h2, s2[0], s2[1], 8 - h2, h2, p, 8 - h2, q, sc2,
        sc1, sc2,
        q, p, p, q, step_gain,
        sc2, diff_needed + 1, flips, sc1 + flips * step_gain, sc2
    )
    return _p4_wrap(noidungcauhoi, loigiai)

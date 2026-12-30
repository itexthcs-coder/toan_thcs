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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang11_p2_b5_c9_ds6(self):
    t1, t2 = random.sample([1, 2, 3, 4, 5, 6], 2)
    while True:
        s1 = [random.randint(1, 6) for _ in range(6)]
        s2 = [random.randint(1, 6) for _ in range(6)]
        h1 = s1.count(t1)
        h2 = s2.count(t2)
        p_1 = 10 * h1 - 5 * (6 - h1)
        p_2 = 10 * h2 - 5 * (6 - h2)
        if h1 >= 1 and h2 >= 1 and p_1 != p_2:
            break
    noidungcauhoi = (
        'Hai dãy thử nghiệm $I$ và $II$ thực hiện gieo con xúc xắc $6$ lần liên tiếp. '
        'Dãy $I$ chọn số $%d$, dãy $II$ chọn số $%d$; mỗi lần gieo trùng số đã chọn được cộng $10$ điểm, khác bị trừ $5$ điểm.\\\\\n'
        'Kết quả $6$ lần gieo: Dãy $I$: $%s$; Dãy $II$: $%s$.\\\\\n'
        'Xét tính đúng sai của các khẳng định sau:'
    ) % (t1, t2, '; '.join(str(x) for x in s1), '; '.join(str(x) for x in s2))
    p1 = (
        ('\\True Dãy $I$ có $%d$ lần xuất hiện mặt $%d$ chấm nên đạt tổng điểm là $%d$' % (h1, t1, p_1),
         'Đúng. Tổng điểm dãy $I$ là $%d \\cdot 10 - %d \\cdot 5 = %d$.' % (h1, 6 - h1, p_1)),
        ('Dãy $I$ đạt tổng điểm là $%d$' % (p_1 + 15),
         'Sai. Tổng điểm đúng của dãy $I$ là $%d$.' % p_1),
    )
    p2 = (
        ('\\True Dãy $II$ có $%d$ lần xuất hiện mặt $%d$ chấm nên đạt tổng điểm là $%d$' % (h2, t2, p_2),
         'Đúng. Tổng điểm dãy $II$ là $%d \\cdot 10 - %d \\cdot 5 = %d$.' % (h2, 6 - h2, p_2)),
        ('Dãy $II$ đạt tổng điểm là $%d$' % (p_2 - 15),
         'Sai. Tổng điểm đúng của dãy $II$ là $%d$.' % p_2),
    )
    win = 'I' if p_1 > p_2 else 'II'
    lose = 'II' if p_1 > p_2 else 'I'
    p3 = (
        ('\\True Sự kiện ``Dãy $%s$ có số điểm lớn hơn dãy $%s$\'\' xảy ra' % (win, lose),
         'Đúng. Vì $%d > %d$ nên dãy $%s$ nhiều điểm hơn dãy $%s$.' % (max(p_1, p_2), min(p_1, p_2), win, lose)),
        ('Sự kiện ``Dãy $%s$ có số điểm lớn hơn dãy $%s$\'\' xảy ra' % (lose, win),
         'Sai. Dãy $%s$ mới có điểm lớn hơn dãy $%s$.' % (win, lose)),
    )
    p4 = (
        ('\\True Sự kiện ``Cả hai dãy đều đạt điểm dương\'\' %s' % ('xảy ra' if (p_1 > 0 and p_2 > 0) else 'không xảy ra'),
         'Đúng. Điểm hai dãy lần lượt là $%d$ và $%d$.' % (p_1, p_2)),
        ('Sự kiện ``Hai dãy có tổng điểm bằng nhau\'\' xảy ra',
         'Sai. Hai dãy có số điểm khác nhau ($%d \\ne %d$).' % (p_1, p_2)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])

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

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D


def bt_dang19_p2_b2_c7_ds9(self):
    def fmt_vn(val):
        s = str(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    lop = random.choice(['9A', '9B', '9C', '9D', '9E'])
    n, pct_miss = random.choice([
        (40, 20), (40, 25), (40, 30),
        (50, 20), (50, 24), (50, 30),
        (30, 20), (30, 30),
    ])
    miss_cnt = n * pct_miss // 100
    rem = n - miss_cnt

    scores = [6, 7, 8, 9, 10]
    idx_miss = random.choice([1, 2, 3])
    miss_score = scores[idx_miss]

    while True:
        other_vals = []
        s_cur = 0
        for i in range(3):
            v = random.randint(3, rem // 2)
            other_vals.append(v)
            s_cur += v
        v_last = rem - s_cur
        if v_last >= 3:
            other_vals.append(v_last)
            break

    counts = []
    it = iter(other_vals)
    for i in range(5):
        if i == idx_miss:
            counts.append(miss_cnt)
        else:
            counts.append(next(it))

    cells = [('$?$' if i == idx_miss else '$%s$' % counts[i]) for i in range(5)]
    other_scores_str = ', '.join(str(scores[i]) for i in range(5) if i != idx_miss)
    other_cnts_str = ' + '.join(str(counts[i]) for i in range(5) if i != idx_miss)

    pct_rem = 100 - pct_miss
    wrong_pct_rem = pct_rem - 5 if pct_rem > 10 else pct_rem + 5
    wrong_n = n - 4
    wrong_miss = miss_cnt + 2

    cnt_ge8 = counts[2] + counts[3] + counts[4]
    pct_ge8 = fmt_vn(Decimal(cnt_ge8 * 100) / Decimal(n))
    wrong_ge8 = fmt_vn(Decimal(cnt_ge8 * 100) / Decimal(n) - Decimal('5'))

    bang = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|}\n'
        '\\hline\n'
        'Điểm thi & $6$ & $7$ & $8$ & $9$ & $10$ \\\\ \n'
        '\\hline\n'
        'Số học sinh & %s & %s & %s & %s & %s \\\\ \n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}' % (cells[0], cells[1], cells[2], cells[3], cells[4])
    )

    noidungcauhoi = ('Điểm thi thử môn Toán của học sinh lớp %s được thống kê như bảng sau:%sBiết số học sinh đạt điểm $%s$ chiếm tỉ lệ $%s\\%%$ tổng số học sinh của lớp. Xét tính đúng sai của các khẳng định sau:' % (
        lop, bang, miss_score, pct_miss
    ))

    nb_da_1_d = '\\True Tổng số học sinh đạt các mức điểm $%s$ chiếm $%s\\%%$ tổng số học sinh của lớp' % (other_scores_str, pct_rem)
    nb_da_1_s = 'Tổng số học sinh đạt các mức điểm $%s$ chiếm $%s\\%%$ tổng số học sinh của lớp' % (other_scores_str, wrong_pct_rem)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    th_da_1_d = '\\True Lớp %s có tất cả $%s$ học sinh dự thi' % (lop, n)
    th_da_1_s = 'Lớp %s có tất cả $%s$ học sinh dự thi' % (lop, wrong_n)
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    vd_da_1_d = '\\True Có $%s$ học sinh đạt điểm $%s$' % (miss_cnt, miss_score)
    vd_da_1_s = 'Có $%s$ học sinh đạt điểm $%s$' % (wrong_miss, miss_score)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    vdc_da_1_d = '\\True Tỉ lệ học sinh đạt từ $8$ điểm trở lên của lớp %s là $%s\\%%$' % (lop, pct_ge8)
    vdc_da_1_s = 'Tỉ lệ học sinh đạt từ $8$ điểm trở lên của lớp %s là $%s\\%%$' % (lop, wrong_ge8)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    loigiai_nb_1 = ('Đúng. ' if '\\True' in nb_da_1 else 'Sai. ') + (
        'Vì học sinh đạt điểm $%s$ chiếm $%s\\%%$ nên tổng số học sinh đạt các mức điểm còn lại chiếm $100\\%% - %s\\%% = %s\\%%$.' % (
            miss_score, pct_miss, pct_miss, pct_rem
        )
    )
    loigiai_th_1 = ('Đúng. ' if '\\True' in th_da_1 else 'Sai. ') + (
        'Tổng số học sinh đạt các điểm $%s$ là $%s = %s$ (em), ứng với $%s\\%%$ sĩ số. Vậy lớp %s có $n = %s : %s\\%% = %s$ (học sinh).' % (
            other_scores_str, other_cnts_str, rem, pct_rem, lop, rem, pct_rem, n
        )
    )
    loigiai_vd_1 = ('Đúng. ' if '\\True' in vd_da_1 else 'Sai. ') + (
        'Số học sinh đạt điểm $%s$ là $%s - %s = %s$ (học sinh).' % (miss_score, n, rem, miss_cnt)
    )
    loigiai_vdc_1 = ('Đúng. ' if '\\True' in vdc_da_1 else 'Sai. ') + (
        'Số học sinh đạt từ $8$ điểm trở lên gồm điểm $8, 9, 10$, có $%s + %s + %s = %s$ (em), chiếm $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.' % (
            counts[2], counts[3], counts[4], cnt_ge8, cnt_ge8, n, pct_ge8
        )
    )

    list_nb_1, list_nb_2 = [nb_da_1], [loigiai_nb_1]
    list_th_1, list_th_2 = [th_da_1], [loigiai_th_1]
    list_vd_1, list_vd_2 = [vd_da_1], [loigiai_vd_1]
    list_vdc_1, list_vdc_2 = [vdc_da_1], [loigiai_vdc_1]

    combined_nb = list(zip(list_nb_1, list_nb_2))
    combined_th = list(zip(list_th_1, list_th_2))
    combined_vd = list(zip(list_vd_1, list_vd_2))
    combined_vdc = list(zip(list_vdc_1, list_vdc_2))
    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)

    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
               '\\choiceTFn \n' +
               '{' + str(shuffled_answers_nb[0]) + '}\n' +
               '{' + str(shuffled_answers_th[0]) + '}\n' +
               '{' + str(shuffled_answers_vd[0]) + '}\n' +
               '{' + str(shuffled_answers_vdc[0]) + '}\n' +
               '\\loigiai{ \n' +
               '\\begin{enumEX}[a)]{1} \n' +
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content

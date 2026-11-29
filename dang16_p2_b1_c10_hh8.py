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


def bt_dang16_p2_b1_c10_hh8(self):
    # Dạng 16 (Thực tế): Khối Rubik tứ diện đều (Pyraminx)
    a = random.choice([8, 9, 10, 11, 12])
    can3 = Decimal('1.732')
    d_dec = (Decimal(str(a)) * can3 / Decimal('2')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    s_xq_dec = (Decimal('1.5') * Decimal(str(a)) * d_dec).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    s_tp_dec = (Decimal('2') * Decimal(str(a)) * d_dec).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    nguong_tren = int(s_tp_dec) + 25

    d_str = str(d_dec).replace('.', ',')
    s_xq_str = str(s_xq_dec).replace('.', ',')
    s_tp_str = str(s_tp_dec).replace('.', ',')

    noidungcauhoi = ('''Một chiếc Rubik hình tứ diện đều (Pyraminx) có độ dài mỗi cạnh bằng $%s\\text{ cm}$ được mô hình hóa bởi hình chóp tam giác đều $S.ABC$. Các mặt của Rubik được dán các miếng đề-can màu phủ kín toàn bộ bề mặt (bỏ qua khe hở giữa các mảnh ghép). Lấy $\\sqrt{3} \\approx 1,732$.
\\begin{center}
\\begin{tabular}{|l|c|}
\\hline
\\textbf{Thông số kĩ thuật} & \\textbf{Giá trị} \\\\
\\hline
Hình dạng & Tứ diện đều $S.ABC$ \\\\
\\hline
Độ dài mỗi cạnh & $%s\\text{ cm}$ \\\\
\\hline
Số mặt dán đề-can & $4$ mặt tam giác đều \\\\
\\hline
\\end{tabular}
\\end{center}
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (2,-1.5);
\\coordinate (C) at (5,0);
\\coordinate (M) at ($(B)!0.5!(C)$);
\\coordinate (N) at ($(A)!0.5!(C)$);
\\coordinate (O) at (intersection of A--M and B--N);
\\coordinate (S) at ($(O)+(0,4.2)$);
\\draw[line width=1pt] (S)--(A) (S)--(B) (S)--(C) (A)--(B)--(C) (S)--(M);
\\draw[line width=1pt, dashed] (A)--(C) (A)--(M) (B)--(N) (S)--(O) (O)--(M);
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[below] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (S) circle (1pt) node[above] {$S$};
\\fill (O) circle (1pt) node[below left] {$O$};
\\fill (M) circle (1pt) node[below right] {$M$};
\\end{tikzpicture}
\\end{center}''' % (a, a))

    da1_d = '\\True Chiếc Rubik này có dạng hình chóp tam giác đều với $4$ mặt đều là tam giác đều cạnh $%s\\text{ cm}$' % (a)
    da1_s = 'Chiếc Rubik này có dạng hình chóp tam giác đều với $3$ mặt bên là tam giác cân và $1$ mặt đáy hình vuông'
    da_1 = random.choice([da1_d, da1_s])
    lg_1 = ('''Khối tứ diện đều là hình chóp tam giác đều đặc biệt có cả $4$ mặt (gồm $1$ mặt đáy và $3$ mặt bên) đều là các tam giác đều cạnh $%s\\text{ cm}$.''' % (a))

    da2_d = '\\True Chiều cao của mỗi mặt tam giác (trung đoạn $SM$) xấp xỉ $%s\\text{ cm}$' % (d_str)
    da2_s = 'Chiều cao của mỗi mặt tam giác (trung đoạn $SM$) xấp xỉ $%s\\text{ cm}$' % (a)
    da_2 = random.choice([da2_d, da2_s])
    lg_2 = ('''Trong tam giác đều $SBC$ cạnh $%s\\text{ cm}$, trung đoạn $SM = \\dfrac{%s\\sqrt{3}}{2} \\approx \\dfrac{%s \\cdot 1,732}{2} \\approx %s\\text{ cm}$.''' % (a, a, a, d_str))

    da3_d = '\\True Tổng diện tích đề-can cần dùng để dán $3$ mặt bên của Rubik xấp xỉ $%s\\text{ cm}^2$' % (s_xq_str)
    da3_s = 'Tổng diện tích đề-can cần dùng để dán $3$ mặt bên của Rubik xấp xỉ $%s\\text{ cm}^2$' % (s_tp_str)
    da_3 = random.choice([da3_d, da3_s])
    lg_3 = ('''Diện tích xung quanh (tổng diện tích $3$ mặt bên) là $S_{xq} = p \\cdot d = \\dfrac{3 \\cdot %s}{2} \\cdot %s \\approx %s\\text{ cm}^2$.''' % (a, d_str, s_xq_str))

    da4_d = '\\True Tổng diện tích đề-can dán cả $4$ mặt của Rubik xấp xỉ $%s\\text{ cm}^2$ và nhỏ hơn $%s\\text{ cm}^2$' % (s_tp_str, nguong_tren)
    da4_s = 'Tổng diện tích đề-can dán cả $4$ mặt của Rubik lớn hơn $%s\\text{ cm}^2$' % (nguong_tren)
    da_4 = random.choice([da4_d, da4_s])
    lg_4 = ('''Tổng diện tích $4$ mặt (diện tích toàn phần) là $S_{tp} = 4 \\cdot \\left(\\dfrac{1}{2} \\cdot %s \\cdot %s\\right) \\approx %s\\text{ cm}^2 < %s\\text{ cm}^2$.''' % (a, d_str, s_tp_str, nguong_tren))

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        da_1 = random.choice([da1_d, da1_s])
        da_2 = random.choice([da2_d, da2_s])
        da_3 = random.choice([da3_d, da3_s])
        da_4 = random.choice([da4_d, da4_s])
        answers = [da_1, da_2, da_3, da_4]
        if 1 <= count_true_answers(answers) <= 3:
            break

    list_1 = [da_1, da_2, da_3, da_4]
    list_2 = [lg_1, lg_2, lg_3, lg_4]
    combined = list(zip(list_1, list_2))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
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
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content

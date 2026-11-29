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


def bt_dang8_p2_b1_c10_hh8(self):
    # Dạng 8: Tính diện tích xung quanh, diện tích đáy và diện tích toàn phần
    a = random.choice([4, 6, 8, 10])
    d = random.choice([5, 7, 9, 11])
    nua_a = a // 2
    p = (3 * a) // 2
    s_xq = p * d
    
    h_day_val = Decimal(str(a)) * Decimal('1.732') / Decimal('2')
    s_day_dec = (Decimal('0.5') * Decimal(str(a)) * h_day_val).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    s_tp_dec = Decimal(str(s_xq)) + s_day_dec
    s_tp_sai_dec = Decimal(str(s_xq)) + (s_day_dec / Decimal('2')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

    s_day_str = str(s_day_dec).replace('.', ',')
    s_tp_str = str(s_tp_dec).replace('.', ',')
    s_tp_sai_str = str(s_tp_sai_dec).replace('.', ',')

    noidungcauhoi = ('''Cho hình chóp tam giác đều $S.ABC$ có cạnh đáy $BC = %s\\text{ cm}$ và trung đoạn $SM = %s\\text{ cm}$. Lấy $\\sqrt{3} \\approx 1,732$.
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
\\end{center}''' % (a, d))

    da1_d = '\\True Diện tích xung quanh của hình chóp bằng $%s\\text{ cm}^2$' % (s_xq)
    da1_s = 'Diện tích xung quanh của hình chóp bằng $%s\\text{ cm}^2$' % (a * d)
    da_1 = random.choice([da1_d, da1_s])
    lg_1 = ('''Nửa chu vi đáy là $p = \\dfrac{3 \\cdot %s}{2} = %s\\text{ cm}$. Diện tích xung quanh là $S_{xq} = p \\cdot d = %s \\cdot %s = %s\\text{ cm}^2$.''' % (a, p, p, d, s_xq))

    da2_d = '\\True Chiều cao $AM$ của tam giác đáy bằng $%s\\sqrt{3}\\text{ cm}$' % (nua_a)
    da2_s = 'Chiều cao $AM$ của tam giác đáy bằng $%s\\sqrt{3}\\text{ cm}$' % (a)
    da_2 = random.choice([da2_d, da2_s])
    lg_2 = ('''Trong tam giác đều $ABC$ cạnh $%s\\text{ cm}$, đường cao $AM = \\sqrt{%s^2 - %s^2} = \\sqrt{%s} = %s\\sqrt{3}\\text{ cm}$.''' % (a, a, nua_a, a**2 - nua_a**2, nua_a))

    da3_d = '\\True Diện tích mặt đáy của hình chóp xấp xỉ $%s\\text{ cm}^2$' % (s_day_str)
    da3_s = 'Diện tích mặt đáy của hình chóp xấp xỉ $%s\\text{ cm}^2$' % (str((s_day_dec * 2).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ','))
    da_3 = random.choice([da3_d, da3_s])
    lg_3 = ('''Diện tích tam giác đáy là $S_{\\text{đáy}} = \\dfrac{1}{2} \\cdot BC \\cdot AM = \\dfrac{1}{2} \\cdot %s \\cdot %s\\sqrt{3} = %s\\sqrt{3} \\approx %s\\text{ cm}^2$.''' % (a, nua_a, nua_a**2, s_day_str))

    da4_d = '\\True Diện tích toàn phần (tổng diện tích các mặt bên và mặt đáy) của hình chóp xấp xỉ $%s\\text{ cm}^2$' % (s_tp_str)
    da4_s = 'Diện tích toàn phần (tổng diện tích các mặt bên và mặt đáy) của hình chóp xấp xỉ $%s\\text{ cm}^2$' % (s_tp_sai_str)
    da_4 = random.choice([da4_d, da4_s])
    lg_4 = ('''Diện tích toàn phần của hình chóp là $S_{tp} = S_{xq} + S_{\\text{đáy}} \\approx %s + %s = %s\\text{ cm}^2$.''' % (s_xq, s_day_str, s_tp_str))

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

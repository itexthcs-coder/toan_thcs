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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def fmt_num(val):
    if isinstance(val, Decimal):
        val = float(val)
    if abs(val - round(val)) < 1e-9:
        return str(int(round(val)))
    s = ("%.2f" % val).rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang19_p2_b1_c10_hh7(self):
    combos = [
        (6, 3, 18, 0.5, 2.5),
        (6, 3, 36, 1.0, 2.0),
        (5, 2, 25, 1.0, 2.0),
        (8, 4, 32, 0.5, 3.5),
        (4, 2, 24, 1.5, 0.5)
    ]
    a, h1, N, dh, gap = random.choice(combos)
    dh_s = fmt_num(dh)
    gap_s = fmt_num(gap)
    h2_s = fmt_num(h1 + dh)
    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.78, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (2.8,0);\n'
        '\\coordinate (D) at (3.8,1.0);\n'
        '\\coordinate (A) at (1.0,1.0);\n'
        '\\coordinate (B1) at (0,2.8);\n'
        '\\coordinate (C1) at (2.8,2.8);\n'
        '\\coordinate (D1) at (3.8,3.8);\n'
        '\\coordinate (A1) at (1.0,3.8);\n'
        '\\draw[line width=1pt] (B)--(C)--(D)--(D1)--(A1)--(B1)--cycle (B1)--(C1)--(D1) (C)--(C1);\n'
        '\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (A)--(A1);\n'
        '\\draw[line width=0.8pt, dashed] (0,1.4)--(2.8,1.4)--(3.8,2.4);\n'
        '\\node[below] at (1.4,0) {$%s\\text{ dm}$};\n'
        '\\node[left] at (0,0.7) {$%s\\text{ dm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (str(a), str(h1))
    noidungcauhoi = ('Một cái thùng hình lập phương cạnh $%s\\text{ dm}$ đang chứa nước ở độ sâu $%s\\text{ dm}$ (như hình vẽ). Người ta thả $%s$ viên gạch đặc dạng hình hộp chữ nhật kích thước $2\\text{ dm} \\times 1\\text{ dm} \\times 0,5\\text{ dm}$ vào thùng (toàn bộ gạch chìm hoàn toàn trong nước và không hút nước).\n%s' % (str(a), str(h1), str(N), tikz_code))
    list_1 = ['\\True Thể tích của mỗi viên gạch bằng $1\\text{ dm}^3$', 'Thể tích của mỗi viên gạch bằng $2\\text{ dm}^3$']
    lg_1 = 'Thể tích mỗi viên gạch là $2 \\cdot 1 \\cdot 0,5 = 1\\text{ dm}^3$.'

    list_2 = ['\\True Tổng thể tích của $%s$ viên gạch bằng $%s\\text{ dm}^3$' % (str(N), str(N)), 'Tổng thể tích của $%s$ viên gạch bằng $%s\\text{ dm}^3$' % (str(N), str(2 * N))]
    lg_2 = 'Tổng thể tích của $%s$ viên gạch là $%s \\cdot 1 = %s\\text{ dm}^3$.' % (str(N), str(N), str(N))

    list_3 = ['\\True Mực nước trong thùng dâng thêm $%s\\text{ dm}$, đạt độ cao $%s\\text{ dm}$' % (dh_s, h2_s), 'Mực nước trong thùng dâng thêm $%s\\text{ dm}$' % fmt_num(dh + 1)]
    lg_3 = 'Diện tích đáy thùng là $%s^2 = %s\\text{ dm}^2$. Độ dâng của mực nước là $\\dfrac{%s}{%s} = %s\\text{ dm}$, nên mực nước mới cao $%s + %s = %s\\text{ dm}$.' % (str(a), str(a * a), str(N), str(a * a), dh_s, str(h1), dh_s, h2_s)

    list_4 = ['\\True Nước trong thùng lúc sau còn cách miệng thùng $%s\\text{ dm}$' % gap_s, 'Nước trong thùng bị tràn ra ngoài sau khi thả gạch']
    lg_4 = 'Khoảng cách từ mặt nước đến miệng thùng là $%s - %s = %s\\text{ dm} > 0$, nên nước không bị tràn.' % (str(a), h2_s, gap_s)
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        a1 = random.choice(list_1)
        a2 = random.choice(list_2)
        a3 = random.choice(list_3)
        a4 = random.choice(list_4)
        answers = [a1, a2, a3, a4]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip([a1, a2, a3, a4], [lg_1, lg_2, lg_3, lg_4]))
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

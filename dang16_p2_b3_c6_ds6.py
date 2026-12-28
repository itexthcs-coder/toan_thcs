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


def bt_dang16_p2_b3_c6_ds6(self):
    # Dạng 16: Bài toán thực tế thời gian hoàn thành công việc theo 3 buổi (TikZ)
    while True:
        T = random.choice([3, 4, 5])
        b1, b2 = random.sample([3, 4, 5, 6], 2)
        a1 = random.choice([i for i in range(1, 2 * b1) if math.gcd(i, b1) == 1])
        a2 = random.choice([i for i in range(1, 2 * b2) if math.gcd(i, b2) == 1])
        f1 = Fraction(a1, b1)
        f2 = Fraction(a2, b2)
        f_done = f1 + f2
        f_rem = Fraction(T, 1) - f_done
        if Fraction(1, 2) < f_rem < Fraction(3, 2) and f_rem.denominator > 1 and f_done.denominator > 1 and f1 != f2:
            break

    mc = math.lcm(b1, b2)
    more_s = 'buổi chiều' if f2 > f1 else 'buổi sáng'

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\draw[line width=1.2pt] (0,0)--(8.4,0);\n'
        '\\draw[line width=1pt] (0,-0.15)--(0,0.15) (3.0,-0.15)--(3.0,0.15) (6.0,-0.15)--(6.0,0.15) (8.4,-0.15)--(8.4,0.15);\n'
        '\\node[above] at (1.5,0.12) {Sáng: $\\dfrac{%s}{%s}$ giờ};\n'
        '\\node[above] at (4.5,0.12) {Chiều: $\\dfrac{%s}{%s}$ giờ};\n'
        '\\node[above] at (7.2,0.12) {Tối: ? giờ};\n'
        '\\draw[<->, thin] (0,-0.45)--(8.4,-0.45) node[midway, below] {Dự kiến tổng cộng $%s$ giờ};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (a1, b1, a2, b2, T)
    )

    noidungcauhoi = ('Bạn Minh ước tính cần $%s$ giờ vào ngày Chủ nhật để hoàn thành một bức tranh tặng mẹ. Buổi sáng bạn dành $\\dfrac{%s}{%s}$ giờ để vẽ, buổi chiều bạn vẽ tiếp $\\dfrac{%s}{%s}$ giờ (như sơ đồ minh họa). Xét tính đúng, sai của các khẳng định sau:\n%s' % (T, a1, b1, a2, b2, tikz))

    l1 = [
        ('\\True Tổng thời gian bạn Minh đã vẽ trong buổi sáng và buổi chiều là $\\dfrac{%s}{%s}$ giờ' % (f_done.numerator, f_done.denominator),
         'Đúng. $\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (giờ).' % (a1, b1, a2, b2, f_done.numerator, f_done.denominator)),
        ('Tổng thời gian đã vẽ trong hai buổi sáng và chiều là $\\dfrac{%s}{%s}$ giờ' % (a1 + a2, b1 + b2),
         'Sai. Phải quy đồng mẫu chung $%s$, được tổng là $\\dfrac{%s}{%s}$ giờ.' % (mc, f_done.numerator, f_done.denominator))
    ]
    l2 = [
        ('\\True Buổi tối bạn Minh cần vẽ thêm $\\dfrac{%s}{%s}$ giờ nữa để hoàn thành bức tranh' % (f_rem.numerator, f_rem.denominator),
         'Đúng. $%s - \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = %s - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (giờ).' % (T, a1, b1, a2, b2, T, f_done.numerator, f_done.denominator, f_rem.numerator, f_rem.denominator)),
        ('Buổi tối bạn Minh cần vẽ thêm $\\dfrac{%s}{%s}$ giờ nữa để hoàn thành bức tranh' % (f_rem.numerator + 1, f_rem.denominator),
         'Sai. Số giờ cần vẽ vào buổi tối là $%s - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ giờ.' % (T, f_done.numerator, f_done.denominator, f_rem.numerator, f_rem.denominator))
    ]
    l3 = [
        ('\\True Trong hai buổi đầu, %s bạn Minh vẽ được nhiều thời gian hơn' % (more_s),
         'Đúng. Vì quy đồng mẫu chung $%s$ cho thấy %s có tử số lớn hơn.' % (mc, more_s)),
        ('Thời gian vẽ buổi tối nhiều hơn tổng thời gian đã vẽ hai buổi sáng và chiều',
         'Sai. Vì $\\dfrac{%s}{%s} < \\dfrac{%s}{%s}$ nên buổi tối cần vẽ ít hơn.' % (f_rem.numerator, f_rem.denominator, f_done.numerator, f_done.denominator))
    ]
    f_diff_12 = abs(f1 - f2)
    l4 = [
        ('\\True Độ chênh lệch thời gian vẽ giữa buổi sáng và buổi chiều là $\\dfrac{%s}{%s}$ giờ' % (f_diff_12.numerator, f_diff_12.denominator),
         'Đúng. $|\\dfrac{%s}{%s} - \\dfrac{%s}{%s}| = \\dfrac{%s}{%s}$ (giờ).' % (a1, b1, a2, b2, f_diff_12.numerator, f_diff_12.denominator)),
        ('Tổng số giờ dự kiến $%s$ giờ viết thành hỗn số là $%s\\dfrac{1}{2}$ giờ' % (T, T),
         'Sai. $%s$ là số nguyên (không phải hỗn số).' % (T))
    ]

    while True:
        ds = [random.choice(l1), random.choice(l2), random.choice(l3), random.choice(l4)]
        if 1 <= sum(1 for o, _ in ds if o.startswith('\\True ')) <= 3:
            break

    random.shuffle(ds)
    sa = [o for o, _ in ds]
    ss = [lg for _, lg in ds]

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(sa[0]) + '}\n'
               '{' + str(sa[1]) + '}\n'
               '{' + str(sa[2]) + '}\n'
               '{' + str(sa[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(ss[0]) + '\n'
               '\\item ' + str(ss[1]) + '\n'
               '\\item ' + str(ss[2]) + '\n'
               '\\item ' + str(ss[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content

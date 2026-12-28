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


def bt_dang18_p2_b3_c6_ds6(self):
    # Dạng 18: Phân tích thời gian biểu trong 1 ngày (24 giờ) bằng cộng trừ phân số (TikZ)
    cfgs = [
        (Fraction(1, 3), Fraction(1, 24), Fraction(7, 16)),  # 8h + 1h + 10.5h + 4.5h = 24h
        (Fraction(1, 3), Fraction(1, 12), Fraction(3, 8)),   # 8h + 2h + 9h + 5h = 24h
        (Fraction(1, 4), Fraction(1, 12), Fraction(5, 12)),  # 6h + 2h + 10h + 6h = 24h
        (Fraction(5, 24), Fraction(1, 8), Fraction(5, 12))   # 5h + 3h + 10h + 6h = 24h
    ]
    f_sch, f_ext, f_slp = random.choice(cfgs)
    f_study_tot = f_sch + f_ext
    f_used = f_study_tot + f_slp
    f_pers = Fraction(1, 1) - f_used
    h_study = f_study_tot * 24

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\fill[black!22] (0,0) rectangle (2.6,1.0);\n'
        '\\fill[black!10] (2.6,0) rectangle (5.0,1.0);\n'
        '\\fill[black!30] (5.0,0) rectangle (8.0,1.0);\n'
        '\\draw[line width=1pt] (0,0) rectangle (10.0,1.0);\n'
        '\\draw[line width=0.8pt] (2.6,0)--(2.6,1.0) (5.0,0)--(5.0,1.0) (8.0,0)--(8.0,1.0);\n'
        '\\node at (1.3,0.5) {Học: $\\dfrac{%s}{%s}$};\n'
        '\\node at (3.8,0.5) {Ngoại khóa};\n'
        '\\node at (6.5,0.5) {Ăn, ngủ: $\\dfrac{%s}{%s}$};\n'
        '\\node at (9.0,0.5) {Cá nhân};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (f_sch.numerator, f_sch.denominator, f_slp.numerator, f_slp.denominator)
    )

    noidungcauhoi = ('Bạn Hà nhẩm tính thời gian biểu trong một ngày ($24$ giờ) như sau: $\\dfrac{%s}{%s}$ thời gian dành cho việc học ở trường, $\\dfrac{%s}{%s}$ thời gian cho hoạt động ngoại khóa, $\\dfrac{%s}{%s}$ thời gian cho ăn, ngủ; còn lại là thời gian cho việc cá nhân (minh họa như thanh tỉ lệ).\n%s\nXét tính đúng, sai của các khẳng định sau:' % (f_sch.numerator, f_sch.denominator, f_ext.numerator, f_ext.denominator, f_slp.numerator, f_slp.denominator, tikz))

    l1 = [
        ('\\True Tổng thời gian học ở trường và hoạt động ngoại khóa chiếm $\\dfrac{%s}{%s}$ thời gian trong ngày' % (f_study_tot.numerator, f_study_tot.denominator),
         'Đúng. $\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (thời gian trong ngày).' % (f_sch.numerator, f_sch.denominator, f_ext.numerator, f_ext.denominator, f_study_tot.numerator, f_study_tot.denominator)),
        ('Tổng thời gian học ở trường và ngoại khóa bằng $\\dfrac{%s}{%s}$ ngày' % (f_study_tot.numerator + 1, f_study_tot.denominator),
         'Sai. Cộng hai phân số được $\\dfrac{%s}{%s}$ thời gian trong ngày.' % (f_study_tot.numerator, f_study_tot.denominator))
    ]
    l2 = [
        ('\\True Thời gian dành cho việc cá nhân chiếm $\\dfrac{%s}{%s}$ thời gian trong ngày' % (f_pers.numerator, f_pers.denominator),
         'Đúng. $1 - \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right) = 1 - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (ngày).' % (f_study_tot.numerator, f_study_tot.denominator, f_slp.numerator, f_slp.denominator, f_used.numerator, f_used.denominator, f_pers.numerator, f_pers.denominator)),
        ('Thời gian dành cho việc cá nhân chiếm $\\dfrac{%s}{%s}$ thời gian trong ngày' % (f_used.numerator, f_used.denominator),
         'Sai. $\\dfrac{%s}{%s}$ là tổng thời gian đã dùng cho học, ngoại khóa và ăn ngủ; phần việc cá nhân là $\\dfrac{%s}{%s}$.' % (f_used.numerator, f_used.denominator, f_pers.numerator, f_pers.denominator))
    ]
    l3 = [
        ('\\True Tổng thời gian học ở trường và ngoại khóa đúng bằng $%s$ giờ mỗi ngày' % (h_study.numerator),
         'Đúng. $\\dfrac{%s}{%s}$ của $24$ giờ bằng $%s$ giờ.' % (f_study_tot.numerator, f_study_tot.denominator, h_study.numerator)),
        ('Thời gian học ở trường ít hơn thời gian cho hoạt động ngoại khóa',
         'Sai. Vì $\\dfrac{%s}{%s} > \\dfrac{%s}{%s}$ nên thời gian học ở trường nhiều hơn.' % (f_sch.numerator, f_sch.denominator, f_ext.numerator, f_ext.denominator))
    ]
    f_more_slp = f_slp - f_study_tot
    l4 = [
        ('\\True Thời gian dành cho ăn, ngủ nhiều hơn tổng thời gian học và ngoại khóa' if f_more_slp > 0 else '\\True Tổng thời gian học và ngoại khóa nhiều hơn thời gian ăn, ngủ',
         'Đúng. Hiệu hai phần này là $\\left|\\dfrac{%s}{%s} - \\dfrac{%s}{%s}\\right| = \\dfrac{%s}{%s} > 0$.' % (f_slp.numerator, f_slp.denominator, f_study_tot.numerator, f_study_tot.denominator, abs(f_more_slp).numerator, abs(f_more_slp).denominator)) if f_more_slp != 0 else
        ('\\True Thời gian ăn, ngủ bằng đúng tổng thời gian học ở trường và ngoại khóa',
         'Đúng. Cả hai phần đều bằng $\\dfrac{%s}{%s}$ ngày.' % (f_slp.numerator, f_slp.denominator)),
        ('Thời gian cho việc cá nhân nhiều hơn thời gian ăn, ngủ',
         'Sai. Vì $\\dfrac{%s}{%s} < \\dfrac{%s}{%s}$ nên thời gian việc cá nhân ít hơn.' % (f_pers.numerator, f_pers.denominator, f_slp.numerator, f_slp.denominator))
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

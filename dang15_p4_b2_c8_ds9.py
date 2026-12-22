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


def bt_dang15_p4_b2_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    def fmt_frac(num, den):
        fr = Fraction(num, den)
        if fr.denominator == 1:
            return str(fr.numerator)
        return '\\dfrac{%s}{%s}' % (fr.numerator, fr.denominator)

    if dang == '1':
        boy_pool = ['An', 'Bình', 'Cường', 'Dũng']
        girl_pool = ['Dung', 'Hoa', 'Lan', 'Mai']
        n_boy, n_girl = random.choice([(3, 2), (2, 3), (4, 2), (2, 4), (3, 3)])
        boys = boy_pool[:n_boy]
        girls = girl_pool[:n_girl]
        students = [(name, 'M') for name in boys] + [(name, 'F') for name in girls]
        total = len(students)

        pairs = list(itertools.combinations(students, 2))
        n_omega = len(pairs)
        omega_str = '; '.join('\\{\\text{%s}, \\text{%s}\\}' % (p[0][0], p[1][0]) for p in pairs)

        target_gender = random.choice(['nam', 'nữ'])
        if target_gender == 'nam':
            e_pairs = [p for p in pairs if p[0][1] == 'M' and p[1][1] == 'M']
        else:
            e_pairs = [p for p in pairs if p[0][1] == 'F' and p[1][1] == 'F']
        nE = len(e_pairs)
        e_str = '; '.join('\\{\\text{%s}, \\text{%s}\\}' % (p[0][0], p[1][0]) for p in e_pairs)
        pE_raw = '\\dfrac{%s}{%s}' % (nE, n_omega)
        pE_simp = fmt_frac(nE, n_omega)
        pE_tex = pE_raw if pE_raw == pE_simp else '%s = %s' % (pE_raw, pE_simp)

        nF = n_boy * n_girl
        pF_raw = '\\dfrac{%s}{%s}' % (nF, n_omega)
        pF_simp = fmt_frac(nF, n_omega)
        pF_tex = pF_raw if pF_raw == pF_simp else '%s = %s' % (pF_raw, pF_simp)

        boys_str = ', '.join(boys)
        girls_str = ', '.join(girls)

        noidungcauhoi = (
            'Nhóm học tập có $%s$ học sinh gồm $%s$ bạn nam là %s và $%s$ bạn nữ là %s. '
            'Cô giáo chọn ngẫu nhiên $2$ bạn trong nhóm để tham gia hội thảo. Tính xác suất của các biến cố:\\\\\n'
            'a) $E$: ``Cả hai bạn được chọn đều là %s\'\';\\\\\n'
            'b) $F$: ``Trong hai bạn được chọn có cả nam và nữ\'\'.'
        ) % (total, n_boy, boys_str, n_girl, girls_str, target_gender)

        loigiai = (
            'Không gian mẫu $\\Omega$ gồm $%s$ cặp học sinh đồng khả năng:\\\\\n'
            '$\\Omega = \\{%s\\}$, suy ra $n(\\Omega) = %s$.\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Các kết quả thuận lợi cho biến cố $E$ là $%s$, suy ra $n(E) = %s$.\\\\\n'
            'Vậy xác suất của biến cố $E$ là $P(E) = %s$.\n'
            '\\item Có $%s \\cdot %s = %s$ cặp gồm một bạn nam và một bạn nữ, suy ra $n(F) = %s$.\\\\\n'
            'Vậy xác suất của biến cố $F$ là $P(F) = %s$.\n'
            '\\end{enumEX}'
        ) % (n_omega, omega_str, n_omega, e_str, nE, pE_tex, n_boy, n_girl, nF, nF, pF_tex)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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


def bt_dang3_p4_b2_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        def fmt_frac(num, den):
            f = Fraction(num, den)
            if f.denominator == 1:
                return str(f.numerator)
            return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

        n_acts = random.choice([3, 4])
        if n_acts == 3:
            acts = [('Hát', 'H'), ('Múa', 'M'), ('Kịch', 'K')]
            n_word = 'ba'
        else:
            acts = [('Hát', 'H'), ('Múa', 'M'), ('Kịch', 'K'), ('Nhảy', 'N')]
            n_word = 'bốn'

        codes = [c for _, c in acts]
        perms = [''.join(p) for p in itertools.permutations(codes)]
        n_omega = len(perms)
        omega_str = '; '.join(perms)
        acts_desc = ', '.join('%s ($%s$)' % (name, code) for name, code in acts[:-1]) + ' và %s ($%s$)' % acts[-1]

        # Câu a
        act_a = random.choice(acts)
        pos_text, pos_idx = random.choice([('đầu tiên', 0), ('cuối cùng', -1)])
        fav_a = [p for p in perms if p[pos_idx] == act_a[1]]
        pa_str = fmt_frac(len(fav_a), n_omega)
        pa_step = '\\dfrac{%s}{%s} = %s' % (len(fav_a), n_omega, pa_str)

        # Câu b
        act_1, act_2 = random.sample(acts, 2)
        mode_b = random.choice(['after', 'adjacent'])
        if mode_b == 'after':
            cond_b_text = 'Tiết mục %s biểu diễn sau tiết mục %s' % (act_1[0], act_2[0])
            fav_b = [p for p in perms if p.index(act_1[1]) > p.index(act_2[1])]
            note_b = 'chữ $%s$ đứng sau chữ $%s$' % (act_1[1], act_2[1])
        else:
            cond_b_text = 'Hai tiết mục %s và %s được biểu diễn liên tiếp nhau' % (act_1[0], act_2[0])
            fav_b = [p for p in perms if abs(p.index(act_1[1]) - p.index(act_2[1])) == 1]
            note_b = 'hai chữ $%s$ và $%s$ đứng cạnh nhau' % (act_1[1], act_2[1])
        pb_str = fmt_frac(len(fav_b), n_omega)
        pb_step = '\\dfrac{%s}{%s} = %s' % (len(fav_b), n_omega, pb_str)

        noidungcauhoi = (
            'Trong buổi sinh hoạt lớp, %s tiết mục văn nghệ gồm %s được xếp ngẫu nhiên thứ tự biểu diễn từ tiết mục thứ nhất đến tiết mục thứ %s. Tính xác suất của các biến cố:\\\\\n'
            'a) $A$: ``Tiết mục %s được biểu diễn %s\'\';\\\\\n'
            'b) $B$: ``%s\'\'.'
            % (n_word, acts_desc, n_word, act_a[0], pos_text, cond_b_text)
        )

        loigiai = (
            'Không gian mẫu của phép thử gồm $%s$ thứ tự biểu diễn đồng khả năng:\\\\\n'
            '$\\Omega = \\{%s\\}$, suy ra $n(\\Omega) = %s$.\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Các kết quả thuận lợi cho biến cố $A$ là $%s$, suy ra $n(A) = %s$.\\\\\n'
            'Vậy xác suất của biến cố $A$ là $P(A) = \\dfrac{n(A)}{n(\\Omega)} = %s$.\n'
            '\\item Các kết quả thuận lợi cho biến cố $B$ (%s) là $%s$, suy ra $n(B) = %s$.\\\\\n'
            'Vậy xác suất của biến cố $B$ là $P(B) = \\dfrac{n(B)}{n(\\Omega)} = %s$.\n'
            '\\end{enumEX}'
            % (n_omega, omega_str, n_omega, '; '.join(fav_a), len(fav_a), pa_step,
               note_b, '; '.join(fav_b), len(fav_b), pb_step)
        )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

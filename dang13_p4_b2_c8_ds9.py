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


def bt_dang13_p4_b2_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    def fmt_frac(num, den):
        fr = Fraction(num, den)
        if fr.denominator == 1:
            return str(fr.numerator)
        return '\\dfrac{%s}{%s}' % (fr.numerator, fr.denominator)

    if dang == '1':
        ball_sets = [
            [1, 2, 3, 4],
            [2, 3, 4, 5],
            [1, 2, 3, 4, 5],
            [2, 3, 4, 5, 6],
            [3, 4, 5, 6, 7],
            [1, 3, 4, 5, 6],
            [2, 3, 5, 6, 7]
        ]
        balls = random.choice(ball_sets)
        n = len(balls)
        balls_str = '; '.join(str(b) for b in balls)
        pairs = list(itertools.combinations(balls, 2))
        n_omega = len(pairs)
        omega_str = '; '.join('\\{%s, %s\\}' % (a, b) for a, b in pairs)

        m_pairs = [(a, b) for a, b in pairs if math.gcd(a, b) == 1]
        nM = len(m_pairs)
        m_str = '; '.join('\\{%s, %s\\}' % (a, b) for a, b in m_pairs)
        pM_raw = '\\dfrac{%s}{%s}' % (nM, n_omega)
        pM_simp = fmt_frac(nM, n_omega)
        pM_tex = pM_raw if pM_raw == pM_simp else '%s = %s' % (pM_raw, pM_simp)

        div_k = random.choice([2, 3, 4])
        n_pairs = [(a, b) for a, b in pairs if (a + b) % div_k == 0]
        nN = len(n_pairs)
        n_str = '; '.join('\\{%s, %s\\} \\text{ (tổng } %s\\text{)}' % (a, b, a + b) for a, b in n_pairs)
        pN_raw = '\\dfrac{%s}{%s}' % (nN, n_omega)
        pN_simp = fmt_frac(nN, n_omega)
        pN_tex = pN_raw if pN_raw == pN_simp else '%s = %s' % (pN_raw, pN_simp)

        noidungcauhoi = (
            'Một hộp đựng $%s$ viên bi cùng khối lượng và kích thước, được đánh số $%s$. Lấy ngẫu nhiên đồng thời $2$ viên bi từ trong hộp. Tính xác suất của các biến cố:\\\\\n'
            'a) $M$: ``Hai số ghi trên hai viên bi là hai số nguyên tố cùng nhau\'\';\\\\\n'
            'b) $N$: ``Tổng hai số ghi trên hai viên bi là một số chia hết cho $%s$\'\'.'
        ) % (n, balls_str, div_k)

        loigiai = (
            'Vì lấy đồng thời $2$ viên bi nên không phân biệt thứ tự. Không gian mẫu $\\Omega$ gồm $%s$ kết quả đồng khả năng:\\\\\n'
            '$\\Omega = \\{%s\\}$, suy ra $n(\\Omega) = %s$.\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Các cặp số nguyên tố cùng nhau (có ước chung lớn nhất bằng $1$) gồm: $%s$, suy ra $n(M) = %s$.\\\\\n'
            'Vậy xác suất của biến cố $M$ là $P(M) = \\dfrac{n(M)}{n(\\Omega)} = %s$.\n'
            '\\item Các cặp có tổng chia hết cho $%s$ gồm: %s, suy ra $n(N) = %s$.\\\\\n'
            'Vậy xác suất của biến cố $N$ là $P(N) = \\dfrac{n(N)}{n(\\Omega)} = %s$.\n'
            '\\end{enumEX}'
        ) % (n_omega, omega_str, n_omega, m_str, nM, pM_tex, div_k, n_str, nN, pN_tex)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

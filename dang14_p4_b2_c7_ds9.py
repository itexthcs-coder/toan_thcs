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


def bt_dang14_p4_b2_c7_ds9(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        pool_n = [36, 40, 45, 50]
        while True:
            nA = random.choice(pool_n)
            nB = random.choice(pool_n)
            stepA = 100 // math.gcd(nA, 100)
            stepB = 100 // math.gcd(nB, 100)
            pA1 = random.choice([p for p in range(30, 56, stepA)])
            pA2 = random.choice([p for p in range(20, 46, stepA)])
            pA3 = 100 - (pA1 + pA2)
            pB1 = random.choice([p for p in range(30, 56, stepB)])
            pB2 = random.choice([p for p in range(20, 46, stepB)])
            pB3 = 100 - (pB1 + pB2)
            if 10 <= pA3 <= 30 and 10 <= pB3 <= 30 and (pA1, pA2) != (pB1, pB2):
                break

        a1, a2, a3 = (nA * pA1) // 100, (nA * pA2) // 100, (nA * pA3) // 100
        b1, b2, b3 = (nB * pB1) // 100, (nB * pB2) // 100, (nB * pB3) // 100
        c1, c2, c3 = a1 + b1, a2 + b2, a3 + b3
        n_tot = nA + nB

        def fmt_pct_1(m, n):
            exact = Decimal(m * 100) / Decimal(n)
            rounded = exact.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
            op = '=' if exact == rounded else '\\approx'
            return op, str(rounded).replace('.', ',')

        op1, s1 = fmt_pct_1(c1, n_tot)
        op2, s2 = fmt_pct_1(c2, n_tot)
        op3, s3 = fmt_pct_1(c3, n_tot)

        noidungcauhoi = (
            'Kết quả khảo sát phương tiện đến trường của học sinh hai lớp $9\\text{A}$ (sĩ số $%s$ em) và $9\\text{B}$ (sĩ số $%s$ em) được cho như sau:\\\\ '
            '- Lớp $9\\text{A}$: Xe đạp ($%s\\%%$), Xe đạp điện ($%s\\%%$), Đi bộ ($%s\\%%$).\\\\ '
            '- Lớp $9\\text{B}$: Xe đạp ($%s\\%%$), Xe đạp điện ($%s\\%%$), Đi bộ ($%s\\%%$).\\\\ '
            'Hãy lập bảng tần số tương đối chung cho cả hai lớp $9\\text{A}$ và $9\\text{B}$ (làm tròn đến hàng phần mười).'
        ) % (nA, nB, pA1, pA2, pA3, pB1, pB2, pB3)

        loigiai = (
            'Số học sinh đi từng loại phương tiện ở lớp $9\\text{A}$ là: Xe đạp ($%s \\cdot %s\\%% = %s$ em), Xe đạp điện ($%s \\cdot %s\\%% = %s$ em), Đi bộ ($%s \\cdot %s\\%% = %s$ em).\\\\ '
            'Số học sinh đi từng loại phương tiện ở lớp $9\\text{B}$ là: Xe đạp ($%s \\cdot %s\\%% = %s$ em), Xe đạp điện ($%s \\cdot %s\\%% = %s$ em), Đi bộ ($%s \\cdot %s\\%% = %s$ em).\\\\ '
            'Gộp cả hai lớp có tổng cộng $n = %s + %s = %s$ (học sinh), gồm: Xe đạp ($%s$ em), Xe đạp điện ($%s$ em), Đi bộ ($%s$ em).\\\\ '
            'Tần số tương đối chung làm tròn đến hàng phần mười: Xe đạp chiếm $\\dfrac{%s}{%s} \\cdot 100\\%% %s %s\\%%$; Xe đạp điện chiếm $\\dfrac{%s}{%s} \\cdot 100\\%% %s %s\\%%$; Đi bộ chiếm $\\dfrac{%s}{%s} \\cdot 100\\%% %s %s\\%%$.\\\\ '
            '\\begin{center}\n'
            '\\begin{tabular}{|l|c|c|c|}\n'
            '\\hline\n'
            'Phương tiện & Xe đạp & Xe đạp điện & Đi bộ \\\\ \n'
            '\\hline\n'
            'Tần số tương đối & $%s\\%%$ & $%s\\%%$ & $%s\\%%$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (nA, pA1, a1, nA, pA2, a2, nA, pA3, a3, nB, pB1, b1, nB, pB2, b2, nB, pB3, b3, nA, nB, n_tot, c1, c2, c3, c1, n_tot, op1, s1, c2, n_tot, op2, s2, c3, n_tot, op3, s3, s1, s2, s3)
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

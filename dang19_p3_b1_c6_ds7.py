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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang19_p3_b1_c6_ds7(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            u1 = random.choice([4, 5, 8, 10])
            e2_int = random.choice([15, 20, 23, 25])
            mult_k = random.choice([2, 3])
            e1_int = e2_int * mult_k
            vnd2_int = random.choice([425, 450, 525, 550, 625, 650])
            u2 = random.choice([6, 8, 10, 12, 14, 15, 16])
            if u2 == u1:
                continue
            ans_frac = Fraction(u2 * mult_k * vnd2_int, u1 * 10)
            if ans_frac.denominator == 1 and 50 <= ans_frac.numerator <= 2000:
                break

        e1_str = str(Decimal(e1_int) / Decimal(10)).replace('.', ',')
        e2_str = str(Decimal(e2_int) / Decimal(10)).replace('.', ',')
        vnd2_str = str(Decimal(vnd2_int) / Decimal(10)).replace('.', ',')
        eur_u2_frac = Fraction(u2 * e1_int, u1 * 10)
        eur_u2_str = str(eur_u2_frac.numerator) if eur_u2_frac.denominator == 1 else str((Decimal(eur_u2_frac.numerator)/Decimal(eur_u2_frac.denominator)).normalize()).replace('.', ',')
        kq_str = str(ans_frac.numerator)

        noidungcauhoi = ('''Tại một quầy giao dịch ngoại tệ, tỉ giá quy đổi được niêm yết theo bảng sau. Hỏi $%s\\text{ USD}$ quy đổi được bao nhiêu nghìn đồng?\\*
\\begin{center}
\\begin{tabular}{|c|c|}
\\hline
\\textbf{Mức quy đổi chuẩn} & \\textbf{Giá trị tương đương} \\\\
\\hline
$%s\\text{ USD}$ & $%s\\text{ EUR}$ \\\\
\\hline
$%s\\text{ EUR}$ & $%s\\text{ nghìn đồng}$ \\\\
\\hline
\\end{tabular}
\\end{center}'''
                         % (u2, u1, e1_str, e2_str, vnd2_str))

        loigiai = ('''Gọi số $\\text{EUR}$ quy đổi được từ $%s\\text{ USD}$ là $y$ ($\\text{EUR}$, $y > 0$).\\*
Ta có tỉ lệ thức:\\*
$\\dfrac{%s}{%s} = \\dfrac{%s}{y}$\\*
Suy ra $y = \\dfrac{%s \\cdot %s}{%s} = %s$ ($\\text{EUR}$).\\*
Gọi số nghìn đồng quy đổi được từ $%s\\text{ EUR}$ là $x$ (nghìn đồng, $x > 0$).\\*
Ta có tỉ lệ thức:\\*
$\\dfrac{%s}{%s} = \\dfrac{%s}{x}$\\*
Suy ra $x = \\dfrac{%s \\cdot %s}{%s} = %s$ (nghìn đồng).\\*
Vậy $%s\\text{ USD}$ quy đổi được $%s$ nghìn đồng.'''
                   % (u2,
                      u1, u2, e1_str,
                      u2, e1_str, u1, eur_u2_str,
                      eur_u2_str,
                      e2_str, eur_u2_str, vnd2_str,
                      eur_u2_str, vnd2_str, e2_str, kq_str,
                      u2, kq_str))

        dapan = '\\shortans[0]{$%s$}\n' % str(kq_str)
    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

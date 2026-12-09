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

def fmt_vn(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f') if '.' in format(val, 'f') else format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val)

def bt_dang18_p4_b3_c6_ds7(self):
    # Dạng 18: Bài toán trồng cây xanh gắn với chênh lệch số lượng (Lĩnh vực Môi trường - Xã hội)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_lop = [
            (36, 40, 44),
            (35, 40, 45),
            (36, 39, 42),
            (38, 40, 44),
            (34, 38, 42)
        ]
        s1, s2, s3 = random.choice(bo_lop)
        k = random.randint(2, 5)
        chenh_lech = k * (s3 - s1)
        c1, c2, c3 = k * s1, k * s2, k * s3

        noidungcauhoi = ('''Trong phong trào "Tết trồng cây", ba chi đội 7A, 7B, 7C được giao trồng số cây tỉ lệ thuận với số học sinh của mỗi lớp, lần lượt là $%s; %s$ và $%s$ học sinh. Biết rằng chi đội 7C trồng được nhiều hơn chi đội 7A là $%s$ cây. Tính số cây mỗi chi đội đã trồng.\\*
\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
Chi đội & 7A & 7B & 7C \\\\
\\hline
Số học sinh & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}''' % (s1, s2, s3, chenh_lech, s1, s2, s3))

        loigiai = ('''Gọi số cây ba chi đội 7A, 7B, 7C trồng được lần lượt là $x, y, z$ (cây, $x, y, z \\in \\mathbb{N}^*$).\\\\
Vì chi đội 7C trồng được nhiều hơn chi đội 7A là $%s$ cây nên $z - x = %s$.\\\\
Vì số cây trồng được tỉ lệ thuận với số học sinh của mỗi lớp nên ta có:\\\\
$$\\dfrac{x}{%s} = \\dfrac{y}{%s} = \\dfrac{z}{%s}$$
Áp dụng tính chất của dãy tỉ số bằng nhau, ta được:\\\\
$$\\dfrac{x}{%s} = \\dfrac{y}{%s} = \\dfrac{z}{%s} = \\dfrac{z - x}{%s - %s} = \\dfrac{%s}{%s} = %s$$
Suy ra:\\\\
$x = %s \\cdot %s = %s$ (cây);\\\\
$y = %s \\cdot %s = %s$ (cây);\\\\
$z = %s \\cdot %s = %s$ (cây).\\\\
Vậy số cây ba chi đội 7A, 7B, 7C đã trồng lần lượt là $%s$ cây, $%s$ cây và $%s$ cây.''' % (
            chenh_lech, chenh_lech,
            s1, s2, s3,
            s1, s2, s3, s3, s1, chenh_lech, s3 - s1, k,
            k, s1, c1,
            k, s2, c2,
            k, s3, c3,
            c1, c2, c3
        ))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

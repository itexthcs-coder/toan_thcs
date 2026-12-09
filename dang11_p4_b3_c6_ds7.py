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

def bt_dang11_p4_b3_c6_ds7(self):
    # Dạng 11: Đại lượng A là tổng của hai đại lượng tỉ lệ thuận với x và x^2
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = random.randint(2, 6)
        b = random.randint(2, 5)
        A1 = a * 1 + b * 1
        A2 = a * 2 + b * 4
        x_tinh = random.choice([3, 4, 5])
        A_tinh = a * x_tinh + b * (x_tinh ** 2)

        noidungcauhoi = ('''Cho đại lượng $A$ là tổng của hai đại lượng $M$ và $N$, trong đó $M$ tỉ lệ thuận với $x$, còn $N$ tỉ lệ thuận với $x^2$. Biết khi $x = 1$ thì $A = %s$, và khi $x = 2$ thì $A = %s$. Tính giá trị của $A$ khi $x = %s$.''' % (A1, A2, x_tinh))

        loigiai = ('''Vì $M$ tỉ lệ thuận với $x$ nên $M = ax$ ($a \\neq 0$).\\\\
Vì $N$ tỉ lệ thuận với $x^2$ nên $N = bx^2$ ($b \\neq 0$).\\\\
Do đó $A = M + N = ax + bx^2$.\\\\
- Khi $x = 1$ thì $A = %s$, ta có: $a \\cdot 1 + b \\cdot 1^2 = %s \\Rightarrow a + b = %s$ (1).\\\\
- Khi $x = 2$ thì $A = %s$, ta có: $a \\cdot 2 + b \\cdot 2^2 = %s \\Rightarrow 2a + 4b = %s \\Rightarrow a + 2b = %s$ (2).\\\\
Lấy (2) trừ đi (1) theo từng vế, ta được:\\\\
$$(a + 2b) - (a + b) = %s - %s \\Rightarrow b = %s$$
Thay $b = %s$ vào (1), ta tìm được $a = %s - %s = %s$.\\\\
Vậy công thức của $A$ theo $x$ là $A = %sx + %sx^2$.\\\\
Khi $x = %s$, giá trị của $A$ là:\\\\
$$A = %s \\cdot %s + %s \\cdot %s^2 = %s + %s = %s$$
Vậy khi $x = %s$ thì $A = %s$.''' % (
            A1, A1, A1,
            A2, A2, A2, A2 // 2,
            A2 // 2, A1, b,
            b, A1, b, a,
            a, b,
            x_tinh,
            a, x_tinh, b, x_tinh, a * x_tinh, b * (x_tinh ** 2), A_tinh,
            x_tinh, A_tinh
        ))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

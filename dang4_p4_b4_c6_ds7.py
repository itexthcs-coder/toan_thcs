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

def bt_dang4_p4_b4_c6_ds7(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        # Dạng 4: Chia một số thành ba phần tỉ lệ nghịch với các phân số
        bo_ps = [
            (Fraction(1, 2), Fraction(2, 3), Fraction(3, 4)),
            (Fraction(1, 3), Fraction(1, 4), Fraction(2, 5)),
            (Fraction(2, 3), Fraction(3, 4), Fraction(4, 5)),
            (Fraction(1, 2), Fraction(3, 5), Fraction(3, 4))
        ]
        f1, f2, f3 = random.choice(bo_ps)
        inv1, inv2, inv3 = 1 / f1, 1 / f2, 1 / f3
        msc = math.lcm(inv1.denominator, inv2.denominator, inv3.denominator)
        m1, m2, m3 = int(inv1 * msc), int(inv2 * msc), int(inv3 * msc)
        gcd_all = math.gcd(m1, math.gcd(m2, m3))
        m1, m2, m3 = m1 // gcd_all, m2 // gcd_all, m3 // gcd_all
        k = random.randint(2, 5)
        x_val, y_val, z_val = m1 * k, m2 * k, m3 * k
        tong = x_val + y_val + z_val
        tong_mau = m1 + m2 + m3

        s_f1 = "\\dfrac{%s}{%s}" % (f1.numerator, f1.denominator)
        s_f2 = "\\dfrac{%s}{%s}" % (f2.numerator, f2.denominator)
        s_f3 = "\\dfrac{%s}{%s}" % (f3.numerator, f3.denominator)

        s_i1 = "%s" % inv1.numerator if inv1.denominator == 1 else "\\dfrac{%s}{%s}" % (inv1.numerator, inv1.denominator)
        s_i2 = "%s" % inv2.numerator if inv2.denominator == 1 else "\\dfrac{%s}{%s}" % (inv2.numerator, inv2.denominator)
        s_i3 = "%s" % inv3.numerator if inv3.denominator == 1 else "\\dfrac{%s}{%s}" % (inv3.numerator, inv3.denominator)

        noidungcauhoi = ('''Chia số $%s$ thành ba phần tỉ lệ nghịch với $%s$; $%s$; $%s$. Tìm giá trị mỗi phần.''' % (
            tong, s_f1, s_f2, s_f3
        ))

        loigiai = ('''Gọi ba phần cần tìm lần lượt là $x, y, z$ ($x, y, z > 0$). Theo đề bài, ta có $x + y + z = %s$.\\\\*
        Vì $x, y, z$ tỉ lệ nghịch với $%s$; $%s$; $%s$ nên ta có:
        $$%s x = %s y = %s z \\text{ hay } \\dfrac{x}{%s} = \\dfrac{y}{%s} = \\dfrac{z}{%s}.$$
        Quy đồng mẫu các tỉ số trên (nhân các mẫu với $%s$), ta được:
        $$\\dfrac{x}{%s} = \\dfrac{y}{%s} = \\dfrac{z}{%s}.$$
        Áp dụng tính chất của dãy tỉ số bằng nhau, ta có:
        $$\\dfrac{x}{%s} = \\dfrac{y}{%s} = \\dfrac{z}{%s} = \\dfrac{x + y + z}{%s + %s + %s} = \\dfrac{%s}{%s} = %s.$$
        Suy ra:
        $$x = %s \\cdot %s = %s; \\quad y = %s \\cdot %s = %s; \\quad z = %s \\cdot %s = %s.$$
        Vậy ba phần cần tìm lần lượt là $%s$; $%s$ và $%s$.''' % (
            tong,
            s_f1, s_f2, s_f3,
            s_f1, s_f2, s_f3,
            s_i1, s_i2, s_i3,
            msc,
            m1, m2, m3,
            m1, m2, m3, m1, m2, m3, tong, tong_mau, k,
            m1, k, x_val, m2, k, y_val, m3, k, z_val,
            x_val, y_val, z_val
        ))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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

def bt_dang18_p4_b2_c6_ds7(self):
    # Dạng 18: Bài toán thực tế - Quyên góp sách giáo khoa (kết hợp hai tỉ lệ)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_tl = [
            (4, 5, 6, 7),
            (3, 4, 6, 7),
            (2, 3, 4, 5),
            (3, 5, 4, 5)
        ]
        a1, b1, b2, c2 = random.choice(bo_tl)
        l = math.lcm(b1, b2)
        m1 = a1 * (l // b1)
        m2 = l
        m3 = c2 * (l // b2)
        k = random.choice([4, 5, 6, 8])
        s6, s7, s8 = m1 * k, m2 * k, m3 * k
        tong_sach = s6 + s7 + s8

        noidungcauhoi = ("""Trong đợt quyên góp sách tặng học sinh vùng khó khăn, ba khối lớp $6, 7, 8$ của một trường THCS ủng hộ được tổng cộng $%s$ quyển sách. Biết số sách của khối $6$ và khối $7$ tỉ lệ với $%s$ và $%s$; số sách của khối $7$ và khối $8$ tỉ lệ với $%s$ và $%s$. Tính số quyển sách mỗi khối đã quyên góp được."""
                         % (tong_sach, a1, b1, b2, c2))

        loigiai = ("""Gọi số quyển sách ba khối $6, 7, 8$ quyên góp được lần lượt là $x, y, z$ (quyển sách, $x, y, z \\in \\mathbb{N}^*$).\\\\
Theo đề bài, tổng số sách của ba khối là $%s$ quyển nên $x + y + z = %s$.\\\\
Vì số sách của khối $6$ và khối $7$ tỉ lệ với $%s$ và $%s$ nên $\\frac{x}{%s} = \\frac{y}{%s} \\Rightarrow \\frac{x}{%s} = \\frac{y}{%s}$.\\\\
Vì số sách của khối $7$ và khối $8$ tỉ lệ với $%s$ và $%s$ nên $\\frac{y}{%s} = \\frac{z}{%s} \\Rightarrow \\frac{y}{%s} = \\frac{z}{%s}$.\\\\
Suy ra $\\frac{x}{%s} = \\frac{y}{%s} = \\frac{z}{%s}$.\\\\
Áp dụng tính chất của dãy tỉ số bằng nhau, ta có:
$$\\frac{x}{%s} = \\frac{y}{%s} = \\frac{z}{%s} = \\frac{x + y + z}{%s + %s + %s} = \\frac{%s}{%s} = %s.$$
Suy ra $x = %s \\cdot %s = %s$; $y = %s \\cdot %s = %s$; $z = %s \\cdot %s = %s$.\\\\
Vậy khối $6$, khối $7$, khối $8$ lần lượt quyên góp được $%s$ quyển, $%s$ quyển và $%s$ quyển sách."""
                   % (tong_sach, tong_sach,
                      a1, b1, a1, b1, m1, m2,
                      b2, c2, b2, c2, m2, m3,
                      m1, m2, m3,
                      m1, m2, m3, m1, m2, m3, tong_sach, m1 + m2 + m3, k,
                      k, m1, s6, k, m2, s7, k, m3, s8,
                      s6, s7, s8))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

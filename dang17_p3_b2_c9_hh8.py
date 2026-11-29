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


def format_vn(val):
    if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
        return str(int(val))
    d = Decimal(str(val)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    s = format(d, 'f').rstrip('0').rstrip('.')
    return s.replace('.', ',')
def bt_dang17_p3_b2_c9_hh8(self):
    # Dạng 17 (Ứng dụng thực tế): Đo gián tiếp khoảng cách hai bên bờ sông qua mô hình đồng dạng
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        k = random.choice([3, 4, 5, 6])
        ac_phay_cm = random.choice([35, 40, 45, 50])
        ab_phay_cm = random.choice([52, 56, 62, 64, 68])
        ac_phay = Decimal(ac_phay_cm) / Decimal(10)
        ab_phay = Decimal(ab_phay_cm) / Decimal(10)
        ac = ac_phay * Decimal(k)
        ab = ab_phay * Decimal(k)

        ac_phay_str = format_vn(float(ac_phay))
        ab_phay_str = format_vn(float(ab_phay))
        ac_str = format_vn(float(ac))
        ab_str = format_vn(float(ab))

        noidungcauhoi = ('''Để đo khoảng cách giữa hai địa điểm $A$ và $B$ nằm ở hai bên bờ một con sông, người ta chọn một điểm $C$ trên bờ chứa điểm $A$ và lập mô hình $\\triangle A'B'C'$ trên bản vẽ kĩ thuật sao cho $\\widehat{B'A'C'} = \\widehat{BAC}$ và $\\widehat{B'C'A'} = \\widehat{BCA}$. Các số liệu đo đạc được ghi trong bảng sau:
\\begin{center}
\\begin{tabular}{|c|c|c|}
\\hline
Đối tượng & Cạnh $AC$ (hoặc $A'C'$) & Cạnh $AB$ (hoặc $A'B'$) \\\\
\\hline
Thực tế ($\\triangle ABC$) & $AC = %s\\text{ m}$ & $AB = ?\\text{ m}$ \\\\
\\hline
Bản vẽ ($\\triangle A'B'C'$) & $A'C' = %s\\text{ cm}$ & $A'B' = %s\\text{ cm}$ \\\\
\\hline
\\end{tabular}
\\end{center}
Tính khoảng cách thực tế $AB$ giữa hai địa điểm đó (đơn vị: mét).'''
                         % (ac_str, ac_phay_str, ab_phay_str))

        dapan = '\\shortans[0]{$%s$}\n' % ab_str

        loigiai = ('''Đổi đơn vị: $AC = %s\\text{ m} = %s\\text{ cm}$.\\\\
Xét $\\triangle ABC$ và $\\triangle A'B'C'$ có:\\\\
- $\\widehat{BAC} = \\widehat{B'A'C'}$ (theo giả thiết);\\\\
- $\\widehat{BCA} = \\widehat{B'C'A'}$ (theo giả thiết).\\\\
Do đó $\\triangle ABC \\backsim \\triangle A'B'C'$ (góc -- góc).\\\\
Suy ra $\\dfrac{AB}{A'B'} = \\dfrac{AC}{A'C'} = \\dfrac{%s}{%s} = %s$.\\\\
Vậy khoảng cách thực tế $AB$ là:\\\\
$AB = %s \\cdot A'B' = %s \\cdot %s = %s\\text{ (cm)} = %s\\text{ (m)}$.'''
                   % (ac_str, format_vn(float(ac * 100)),
                      format_vn(float(ac * 100)), ac_phay_str, k * 100,
                      k * 100, k * 100, ab_phay_str, format_vn(float(ab * 100)), ab_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

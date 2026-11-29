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
def bt_dang7_p3_b2_c9_hh8(self):
    # Dạng 7: Vận dụng tính chất đường trung tuyến và đường phân giác của hai tam giác đồng dạng
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        p, q = random.choice([(2, 3), (3, 4), (3, 5), (4, 5)])
        m1 = random.choice([3, 4, 5])
        m2 = random.choice([3, 4, 5])
        am = p * m1
        am_phay = q * m1
        ad = p * m2
        ad_phay = q * m2
        tong = am + ad_phay

        noidungcauhoi = ('''Cho $\\triangle ABC \\backsim \\triangle A'B'C'$ theo tỉ số đồng dạng $k = \\dfrac{%s}{%s}$. Gọi $AM, A'M'$ lần lượt là các đường trung tuyến và $AD, A'D'$ lần lượt là các đường phân giác trong của $\\triangle ABC$ và $\\triangle A'B'C'$. Các thông số được cho trong bảng sau:
\\begin{center}
\\begin{tabular}{|c|c|c|}
\\hline
Độ dài $A'M'$ & Tổng $AM + A'D'$ & Độ dài $AD$ \\\\
\\hline
$%s\\text{ cm}$ & $%s\\text{ cm}$ & $?\\text{ cm}$ \\\\
\\hline
\\end{tabular}
\\end{center}
Tính độ dài đoạn thẳng $AD$ (đơn vị: $\\text{cm}$).'''
                         % (p, q, am_phay, tong))

        dapan = '\\shortans[0]{$%s$}\n' % ad

        loigiai = ('''Vì $\\triangle ABC \\backsim \\triangle A'B'C'$ theo tỉ số đồng dạng $k = \\dfrac{%s}{%s}$ và $AM, A'M'$ lần lượt là hai đường trung tuyến tương ứng nên:\\\\
$\\dfrac{AM}{A'M'} = k = \\dfrac{%s}{%s} \\Rightarrow AM = \\dfrac{%s}{%s} \\cdot A'M' = \\dfrac{%s}{%s} \\cdot %s = %s\\text{ (cm)}$.\\\\
Mặt khác, theo giả thiết ta có $AM + A'D' = %s\\text{ cm}$, suy ra:\\\\
$A'D' = %s - AM = %s - %s = %s\\text{ (cm)}$.\\\\
Vì $AD, A'D'$ lần lượt là hai đường phân giác trong tương ứng của $\\triangle ABC$ và $\\triangle A'B'C'$ nên:\\\\
$\\dfrac{AD}{A'D'} = k = \\dfrac{%s}{%s}$.\\\\
Vậy $AD = \\dfrac{%s}{%s} \\cdot A'D' = \\dfrac{%s}{%s} \\cdot %s = %s\\text{ (cm)}$.'''
                   % (p, q, p, q, p, q, p, q, am_phay, am,
                      tong, tong, tong, am, ad_phay,
                      p, q, p, q, p, q, ad_phay, ad))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

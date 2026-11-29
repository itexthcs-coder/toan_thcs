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
def bt_dang13_p3_b2_c9_hh8(self):
    # Dạng 13: Tính độ dài đoạn thẳng tạo bởi đường phân giác và đường song song trong tam giác cân
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        bo_so = [(6, 4), (9, 6), (12, 8), (10, 6), (15, 10), (12, 4)]
        a, b = random.choice(bo_so)
        de_val = Decimal(a * b) / Decimal(a + b)
        kq = de_val.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        de_str = format(kq, 'f').rstrip('0').rstrip('.').replace('.', ',')

        noidungcauhoi = ('''Cho $\\triangle ABC$ cân tại $A$ có $AB = AC = %s\\text{ cm}$, $BC = %s\\text{ cm}$. Đường phân giác của góc $B$ cắt cạnh $AC$ tại $D$. Qua $D$ kẻ đường thẳng song song với $BC$ cắt cạnh $AB$ tại $E$ (như hình vẽ). Tính độ dài đoạn thẳng $DE$ (đơn vị: $\\text{cm}$, làm tròn đến hàng phần trăm nếu là số thập phân).
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\coordinate (A) at (2.0,3.6);
    \\coordinate (B) at (0,0);
    \\coordinate (C) at (4.0,0);
    \\coordinate (D) at ($(A)!0.6!(C)$);
    \\coordinate (E) at ($(A)!0.6!(B)$);
    \\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(D) (E)--(D);
    \\fill (A) circle (1pt) node[above] {$A$};
    \\fill (B) circle (1pt) node[left] {$B$};
    \\fill (C) circle (1pt) node[right] {$C$};
    \\fill (D) circle (1pt) node[right] {$D$};
    \\fill (E) circle (1pt) node[left] {$E$};
\\end{tikzpicture}
\\end{center}'''
                         % (a, b))

        dapan = '\\shortans[0]{$%s$}\n' % de_str

        loigiai = ('''Vì $BD$ là đường phân giác của $\\widehat{ABC}$ nên $\\widehat{ABD} = \\widehat{DBC}$.\\\\
Mặt khác, $DE // BC$ nên $\\widehat{EDB} = \\widehat{DBC}$ (hai góc so le trong).\\\\
Suy ra $\\widehat{ABD} = \\widehat{EDB}$, do đó $\\triangle EBD$ cân tại $E$, suy ra $EB = ED$.\\\\
Đặt $DE = x\\text{ (cm)}$ ($0 < x < %s$), ta có $EB = x\\text{ (cm)}$ và $AE = AB - EB = %s - x\\text{ (cm)}$.\\\\
Vì $DE // BC$ nên $\\triangle ADE \\backsim \\triangle ACB$ (góc -- góc), suy ra:\\\\
$\\dfrac{DE}{BC} = \\dfrac{AE}{AB} \\Leftrightarrow \\dfrac{x}{%s} = \\dfrac{%s - x}{%s}$.\\\\
Nhân chéo, ta được: $%s x = %s(%s - x) = %s - %s x \\Leftrightarrow %s x = %s \\Leftrightarrow x = %s\\text{ (cm)}$.\\\\
Vậy $DE = %s\\text{ cm}$.'''
                   % (b, a, b, a, a, a, b, a, a * b, b, a + b, a * b, de_str, de_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

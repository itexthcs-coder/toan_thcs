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
def bt_dang12_p3_b2_c9_hh8(self):
    # Dạng 12: Ứng dụng tam giác đồng dạng với đường trung trực của cạnh huyền tam giác vuông
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        bo_pytago = [(6, 8, 10), (9, 12, 15), (12, 16, 20), (5, 12, 13), (8, 15, 17)]
        ab, ac, bc = random.choice(bo_pytago)
        cd_val = Decimal(bc ** 2) / Decimal(2 * ac)
        kq = cd_val.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        cd_str = format(kq, 'f').rstrip('0').rstrip('.').replace('.', ',')

        noidungcauhoi = ('''Cho $\\triangle ABC$ vuông tại $A$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$. Đường trung trực của đoạn thẳng $BC$ cắt đường thẳng $AC$ tại $D$ và cắt cạnh $BC$ tại $M$ (như hình vẽ). Tính độ dài đoạn thẳng $CD$ (đơn vị: $\\text{cm}$, nếu kết quả là số thập phân thì làm tròn đến hàng phần trăm).
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\coordinate (A) at (0,0);
    \\coordinate (B) at (0,2.6);
    \\coordinate (C) at (4.2,0);
    \\coordinate (M) at ($(B)!0.5!(C)$);
    \\coordinate (D) at (1.3,0);
    \\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(D);
    \\fill (A) circle (1pt) node[below left] {$A$};
    \\fill (B) circle (1pt) node[above left] {$B$};
    \\fill (C) circle (1pt) node[below right] {$C$};
    \\fill (M) circle (1pt) node[above right] {$M$};
    \\fill (D) circle (1pt) node[below] {$D$};
\\end{tikzpicture}
\\end{center}'''
                         % (ab, ac))

        dapan = '\\shortans[0]{$%s$}\n' % cd_str

        loigiai = ('''Áp dụng định lí Pythagore vào $\\triangle ABC$ vuông tại $A$, ta có:\\\\
$BC^2 = AB^2 + AC^2 = %s^2 + %s^2 = %s + %s = %s \\Rightarrow BC = %s\\text{ (cm)}$.\\\\
Vì $MD$ là đường trung trực của $BC$ nên $MD \\perp BC$ tại trung điểm $M$ của $BC$, suy ra $MC = \\dfrac{BC}{2} = \\dfrac{%s}{2} = %s\\text{ (cm)}$.\\\\
Xét $\\triangle CMD$ và $\\triangle CAB$ có:\\\\
- $\\widehat{CMD} = \\widehat{CAB} = 90^\\circ$;\\\\
- $\\widehat{C}$ là góc chung.\\\\
Do đó $\\triangle CMD \\backsim \\triangle CAB$ (góc -- góc).\\\\
Suy ra $\\dfrac{CD}{CB} = \\dfrac{CM}{CA} \\Rightarrow CD = \\dfrac{CM \\cdot CB}{CA} = \\dfrac{BC^2}{2 \\cdot AC} = \\dfrac{%s}{2 \\cdot %s} = %s\\text{ (cm)}$.'''
                   % (ab, ac, ab ** 2, ac ** 2, bc ** 2, bc,
                      bc, format_vn(bc / 2), bc ** 2, ac, cd_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

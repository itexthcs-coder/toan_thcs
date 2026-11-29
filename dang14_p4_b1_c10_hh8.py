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


def bt_dang14_p4_b1_c10_hh8(self):
    # Dạng 14: Bài toán khối đa diện ghép (Lăng trụ đứng và chóp tam giác đều)
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        a = random.choice([6, 8, 10, 12, 14])
        h_lt = random.randint(10, 20)
        d_chop = random.randint(a + 2, a + 10)
        p = (3 * a) // 2
        s_xq_lt = 3 * a * h_lt
        s_xq_chop = p * d_chop
        s_tong = s_xq_lt + s_xq_chop

        hinh_ve = '''\\begin{center}
\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A1) at (0,0);
\\coordinate (B1) at (2,-1.3);
\\coordinate (C1) at (5,0);
\\coordinate (A) at (0,2.8);
\\coordinate (B) at (2,1.5);
\\coordinate (C) at (5,2.8);
\\coordinate (H) at ($(A)!0.5!(B)$);
\\coordinate (M) at ($(B)!0.5!(C)$);
\\coordinate (O) at (intersection of C--H and A--M);
\\coordinate (S) at ($(O)+(0,3)$);
\\draw[line width=1pt] (A1)--(B1)--(C1) (A)--(B)--(C) (A)--(A1) (B)--(B1) (C)--(C1) (S)--(A) (S)--(B) (S)--(C) (S)--(H);
\\draw[line width=1pt, dashed] (A1)--(C1) (A)--(C);
\\fill (A1) circle (1pt) node[left] {$A'$};
\\fill (B1) circle (1pt) node[below] {$B'$};
\\fill (C1) circle (1pt) node[right] {$C'$};
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (S) circle (1pt) node[above] {$S$};
\\fill (H) circle (1pt) node[left] {$H$};
\\end{tikzpicture}
\\end{center}'''

        noidungcauhoi = ('''Một khối hình học gồm phần dưới là một hình lăng trụ đứng tam giác đều $ABC.A'B'C'$ có cạnh đáy bằng $%s\\text{ cm}$, chiều cao bằng $%s\\text{ cm}$ và phần trên là một hình chóp tam giác đều $S.ABC$ đặt khít lên đáy trên của lăng trụ, có trung đoạn $SH = %s\\text{ cm}$. Tính diện tích bề mặt bên ngoài (không tính mặt đáy dưới $A'B'C'$) của cả khối hình này.\\\\
%s''' % (a, h_lt, d_chop, hinh_ve))

        loigiai = ('''Diện tích bề mặt bên ngoài (không tính mặt đáy dưới $A'B'C'$) của khối hình bằng tổng diện tích xung quanh của hình lăng trụ đứng tam giác đều $ABC.A'B'C'$ và diện tích xung quanh của hình chóp tam giác đều $S.ABC$.\\\\
Diện tích xung quanh của hình lăng trụ đứng tam giác đều $ABC.A'B'C'$ là:\\\\
$S_{xq1} = C_{đáy} \\cdot h_{lt} = (3 \\cdot %s) \\cdot %s = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Nửa chu vi đáy của hình chóp tam giác đều $S.ABC$ là:\\\\
$p = \\frac{3 \\cdot %s}{2} = %s\\text{ (cm)}$.\\\\
Diện tích xung quanh của hình chóp tam giác đều $S.ABC$ là:\\\\
$S_{xq2} = p \\cdot d = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Vậy diện tích bề mặt cần tính của khối hình là:\\\\
$S = S_{xq1} + S_{xq2} = %s + %s = %s\\text{ (cm}^2\\text{)}$.''' % (
            a, h_lt, 3 * a, h_lt, s_xq_lt,
            a, p,
            p, d_chop, s_xq_chop,
            s_xq_lt, s_xq_chop, s_tong
        ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

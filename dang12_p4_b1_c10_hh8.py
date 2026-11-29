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


def bt_dang12_p4_b1_c10_hh8(self):
    # Dạng 12: Bài toán liên quan đến hình khai triển của hình chóp tam giác đều
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        a_lon = random.choice([12, 18, 24, 30, 36])
        a_nho = a_lon // 2
        # Diện tích tam giác đều lớn cạnh a_lon: S_tp = a_lon^2 * sqrt(3) / 4
        # Thể tích tứ diện đều cạnh a_nho: V = a_nho^3 * sqrt(2) / 12
        s_tp_he_so = (a_lon**2) // 4
        s_tp_val = (Decimal(str(s_tp_he_so)) * Decimal(str(math.sqrt(3)))).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        v_val = (Decimal(str(a_nho**3)) * Decimal(str(math.sqrt(2))) / Decimal('12')).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)

        s_tp_str = str(s_tp_val).replace('.', ',')
        v_str = str(v_val).replace('.', ',')

        hinh_ve = '''\\begin{center}
\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (4,0);
\\coordinate (C) at (2,3.464);
\\coordinate (M) at ($(A)!0.5!(B)$);
\\coordinate (N) at ($(B)!0.5!(C)$);
\\coordinate (P) at ($(C)!0.5!(A)$);
\\draw[line width=1pt] (A)--(B)--(C)--cycle;
\\draw[line width=1pt, dashed] (M)--(N)--(P)--cycle;
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[right] {$B$};
\\fill (C) circle (1pt) node[above] {$C$};
\\fill (M) circle (1pt) node[below] {$M$};
\\fill (N) circle (1pt) node[right] {$N$};
\\fill (P) circle (1pt) node[left] {$P$};
\\end{tikzpicture}
\\end{center}'''

        noidungcauhoi = ('''Từ một tấm bìa hình tam giác đều $ABC$ có cạnh bằng $%s\\text{ cm}$, người ta đánh dấu trung điểm $M, N, P$ của các cạnh và gấp lại theo các đường nối trung điểm $MN, NP, PM$ để tạo thành một hình chóp tam giác đều khép kín. Tính diện tích toàn phần và thể tích của hình chóp tạo thành (làm tròn các kết quả đến hàng phần mười).\\\\
%s''' % (a_lon, hinh_ve))

        loigiai = ('''Vì $M, N, P$ là trung điểm các cạnh của tam giác đều $ABC$ cạnh $%s\\text{ cm}$ nên các đoạn nối trung điểm $MN, NP, PM$ chia tam giác $ABC$ thành $4$ tam giác đều bằng nhau, mỗi tam giác đều có cạnh bằng:\\\\
$a = \\frac{%s}{2} = %s\\text{ (cm)}$.\\\\
Khi gấp lại theo các đường $MN, NP, PM$, ta được một hình chóp tam giác đều có tất cả các cạnh đều bằng $%s\\text{ cm}$ và diện tích toàn phần đúng bằng diện tích tấm bìa tam giác đều $ABC$ ban đầu.\\\\
Đường cao của tam giác đều $ABC$ là:\\\\
$h_{ABC} = \\sqrt{%s^2 - %s^2} = \\sqrt{%s - %s} = %s\\sqrt{3}\\text{ (cm)}$.\\\\
Diện tích toàn phần của hình chóp tạo thành là:\\\\
$S_{tp} = S_{ABC} = \\frac{1}{2} \\cdot %s \\cdot %s\\sqrt{3} = %s\\sqrt{3} \\approx %s\\text{ (cm}^2\\text{)}$.\\\\
Hình chóp tạo thành có cạnh đáy $a = %s\\text{ cm}$ nên diện tích mặt đáy là:\\\\
$S_{đáy} = \\frac{S_{tp}}{4} = \\frac{%s\\sqrt{3}}{4} = %s\\sqrt{3}\\text{ (cm}^2\\text{)}$.\\\\
Trung đoạn và đường cao mặt đáy đều bằng $\\frac{%s\\sqrt{3}}{2}\\text{ cm}$, khoảng cách từ trọng tâm đáy đến trung điểm cạnh đáy là $\\frac{1}{3} \\cdot \\frac{%s\\sqrt{3}}{2} = \\frac{%s\\sqrt{3}}{6}\\text{ cm}$.\\\\
Chiều cao của hình chóp tạo thành là:\\\\
$h = \\sqrt{\\left(\\frac{%s\\sqrt{3}}{2}\\right)^2 - \\left(\\frac{%s\\sqrt{3}}{6}\\right)^2} = \\frac{%s\\sqrt{6}}{3}\\text{ (cm)}$.\\\\
Thể tích của hình chóp tạo thành là:\\\\
$V = \\frac{1}{3} S_{đáy} \\cdot h = \\frac{1}{3} \\cdot %s\\sqrt{3} \\cdot \\frac{%s\\sqrt{6}}{3} = \\frac{%s\\sqrt{2}}{12} \\approx %s\\text{ (cm}^3\\text{)}$.''' % (
            a_lon,
            a_lon, a_nho,
            a_nho,
            a_lon, a_nho, a_lon**2, a_nho**2, a_nho,
            a_lon, a_nho, s_tp_he_so, s_tp_str,
            a_nho,
            s_tp_he_so, (a_nho**2) // 4,
            a_nho, a_nho, a_nho,
            a_nho, a_nho, a_nho,
            (a_nho**2) // 4, a_nho, a_nho**3, v_str
        ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

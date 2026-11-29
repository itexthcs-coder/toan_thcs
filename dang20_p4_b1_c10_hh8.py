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


def bt_dang20_p4_b1_c10_hh8(self):
    # Dạng 20: Ứng dụng thực tế - Chi phí sơn trang trí chóp tháp kiến trúc
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        a = random.choice([3, 4, 5, 6, 8])
        d = random.choice([Decimal('4.5'), Decimal('5.2'), Decimal('5.5'), Decimal('6.4'), Decimal('7.5')])
        don_gia = random.choice([80000, 100000, 120000, 150000])
        p = (Decimal('3') * Decimal(str(a))) / Decimal('2')
        sxq = (p * d).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        tong_tien = int((sxq * Decimal(str(don_gia))).quantize(Decimal('1'), rounding=ROUND_HALF_UP))

        d_str = str(d).replace('.', ',')
        p_str = str(p).replace('.', ',') if '.' in str(p) and not str(p).endswith('.0') else str(int(p))
        sxq_str = str(sxq).replace('.', ',') if '.' in str(sxq) and not str(sxq).endswith('.0') else str(int(sxq))
        don_gia_str = f"{don_gia:,}".replace(',', '.')
        tong_tien_str = f"{tong_tien:,}".replace(',', '.')

        hinh_ve = '''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (2,-1.5);
\\coordinate (C) at (5,0);
\\coordinate (H) at ($(A)!0.5!(B)$);
\\coordinate (M) at ($(B)!0.5!(C)$);
\\coordinate (O) at (intersection of C--H and A--M);
\\coordinate (S) at ($(O)+(0,3.8)$);
\\draw[line width=1pt] (S)--(A) (S)--(B) (S)--(C) (A)--(B)--(C) (S)--(H);
\\draw[line width=1pt, dashed] (A)--(C) (C)--(H) (A)--(M) (S)--(O) (O)--(H);
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[below] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (S) circle (1pt) node[above] {$S$};
\\fill (H) circle (1pt) node[below left] {$H$};
\\fill (O) circle (1pt) node[below] {$O$};
\\end{tikzpicture}
\\end{center}'''

        noidungcauhoi = ('''Phần mái của một tháp đồng hồ công viên có dạng hình chóp tam giác đều $S.ABC$ với cạnh đáy dài $%s\\text{ m}$ và trung đoạn dài $%s\\text{ m}$. Ban quản lý công viên thuê thợ sơn chống thấm toàn bộ mặt ngoài phần mái chóp này với chi phí tiền công và vật liệu là $%s\\text{ đồng/m}^2$. Tính tổng số tiền ban quản lý cần chi trả.\\\\
%s''' % (a, d_str, don_gia_str, hinh_ve))

        loigiai = ('''Nửa chu vi mặt đáy của phần mái tháp hình chóp tam giác đều là:\\\\
$p = \\frac{3 \\cdot %s}{2} = %s\\text{ (m)}$.\\\\
Diện tích xung quanh (tổng diện tích các mặt ngoài cần sơn) của phần mái tháp là:\\\\
$S_{xq} = p \\cdot d = %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\
Tổng số tiền ban quản lý công viên cần chi trả là:\\\\
$T = %s \\cdot %s = %s\\text{ (đồng)}$.\\\\
\\begin{center}
\\begin{tabular}{|l|c|}
\\hline
\\textbf{Hạng mục} & \\textbf{Thông số} \\\\
\\hline
Cạnh đáy mái tháp & $%s\\text{ m}$ \\\\
\\hline
Trung đoạn mái tháp & $%s\\text{ m}$ \\\\
\\hline
Diện tích cần sơn $S_{xq}$ & $%s\\text{ m}^2$ \\\\
\\hline
Đơn giá thi công & $%s\\text{ đồng/m}^2$ \\\\
\\hline
Tổng chi phí & $%s\\text{ đồng}$ \\\\
\\hline
\\end{tabular}
\\end{center}''' % (
            a, p_str,
            p_str, d_str, sxq_str,
            sxq_str, don_gia_str, tong_tien_str,
            a, d_str, sxq_str, don_gia_str, tong_tien_str
        ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

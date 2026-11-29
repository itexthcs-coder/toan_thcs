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


def bt_dang7_p4_b1_c10_hh8(self):
    # Dạng 7: Tính thể tích khi biết trung đoạn và đường cao mặt đáy
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        # Chọn OH, SO, d là bộ ba Pythagore, và AH = 3 * OH
        bo_so = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15)]
        oh, so, d = random.choice(bo_so)
        ah = 3 * oh
        # Trong tam giác đều, AH = a * sqrt(3) / 2 => a = 2 * AH / sqrt(3) = 2 * oh * sqrt(3)
        # S_day = 1/2 * a * AH = 1/2 * (2 * oh * sqrt(3)) * (3 * oh) = 3 * oh^2 * sqrt(3)
        # V = 1/3 * S_day * SO = oh^2 * SO * sqrt(3)
        he_so_s = 3 * (oh**2)
        he_so_v = (oh**2) * so
        v_approx = (Decimal(str(he_so_v)) * Decimal('1.73')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        v_str = str(v_approx).replace('.', ',')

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

        noidungcauhoi = ('''Cho hình chóp tam giác đều $S.ABC$ có đường cao $SO$, đường cao mặt đáy $CH = %s\\text{ cm}$ ($H$ là trung điểm $AB$) và trung đoạn $SH = %s\\text{ cm}$. Biết trọng tâm $O$ của tam giác $ABC$ thỏa mãn $OH = \\frac{1}{3}CH$, hãy tính chiều cao $SO$ và thể tích của hình chóp (làm tròn kết quả đến chữ số thập phân thứ hai, lấy $\\sqrt{3} \\approx 1,73$).\\\\
%s''' % (ah, d, hinh_ve))

        loigiai = ('''Ta có: $OH = \\frac{1}{3}CH = \\frac{1}{3} \\cdot %s = %s\\text{ (cm)}$.\\\\
Vì $SO$ là đường cao của hình chóp tam giác đều $S.ABC$ nên $SO \\perp (ABC)$, suy ra tam giác $SOH$ vuông tại $O$.\\\\
Áp dụng định lí Pythagore vào tam giác $SOH$ vuông tại $O$, ta có:\\\\
$SH^2 = SO^2 + OH^2$\\\\
$%s^2 = SO^2 + %s^2$\\\\
$SO^2 = %s - %s = %s$\\\\
$SO = %s\\text{ (cm)}$.\\\\
Gọi độ dài cạnh đáy của tam giác đều $ABC$ là $a\\text{ (cm)}$ ($a > 0$).\\\\
Áp dụng định lí Pythagore trong tam giác $AHC$ vuông tại $H$ (với $AH = \\frac{a}{2}$):\\\\
$AC^2 = AH^2 + CH^2 \\Rightarrow a^2 = \\frac{a^2}{4} + %s^2 \\Rightarrow \\frac{3a^2}{4} = %s \\Rightarrow a^2 = %s \\Rightarrow a = %s\\sqrt{3}\\text{ (cm)}$.\\\\
Diện tích mặt đáy $ABC$ là:\\\\
$S = \\frac{1}{2} \\cdot AB \\cdot CH = \\frac{1}{2} \\cdot %s\\sqrt{3} \\cdot %s = %s\\sqrt{3}\\text{ (cm}^2\\text{)}$.\\\\
Thể tích của hình chóp tam giác đều $S.ABC$ là:\\\\
$V = \\frac{1}{3}S \\cdot SO = \\frac{1}{3} \\cdot %s\\sqrt{3} \\cdot %s = %s\\sqrt{3} \\approx %s \\cdot 1,73 = %s\\text{ (cm}^3\\text{)}$.''' % (
            ah, oh,
            d, oh,
            d**2, oh**2, so**2,
            so,
            ah, ah**2, (4 * ah**2) // 3, 2 * oh,
            2 * oh, ah, he_so_s,
            he_so_s, so, he_so_v, he_so_v, v_str
        ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

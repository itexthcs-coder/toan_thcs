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
def bt_dang9_p3_b2_c9_hh8(self):
    # Dạng 9: Tính tổng chu vi hai tam giác đồng dạng bên trong một tam giác
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        p, q = random.choice([(2, 1), (3, 1), (3, 2), (4, 1), (5, 2)])
        k_cv = random.choice([3, 4, 5, 6])
        chu_vi_abc = (p + q) * k_cv

        noidungcauhoi = ('''Cho $\\triangle ABC$ có chu vi bằng $%s\\text{ cm}$. Trên cạnh $BC$ lấy điểm $M$ sao cho $\\dfrac{BM}{MC} = \\dfrac{%s}{%s}$. Qua $M$ kẻ đường thẳng song song với $AB$ cắt $AC$ tại $N$, đồng thời qua $M$ kẻ đường thẳng song song với $AC$ cắt $AB$ tại $P$ (như hình vẽ). Tính tổng chu vi của hai tam giác $\\triangle PBM$ và $\\triangle NMC$ (đơn vị: $\\text{cm}$).
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\coordinate (A) at (1.8,3.2);
    \\coordinate (B) at (0,0);
    \\coordinate (C) at (4.8,0);
    \\coordinate (M) at ($(B)!0.62!(C)$);
    \\coordinate (P) at ($(B)!0.62!(A)$);
    \\coordinate (N) at ($(C)!0.38!(A)$);
    \\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(P) (M)--(N);
    \\fill (A) circle (1pt) node[above] {$A$};
    \\fill (B) circle (1pt) node[left] {$B$};
    \\fill (C) circle (1pt) node[right] {$C$};
    \\fill (M) circle (1pt) node[below] {$M$};
    \\fill (P) circle (1pt) node[left] {$P$};
    \\fill (N) circle (1pt) node[right] {$N$};
\\end{tikzpicture}
\\end{center}'''
                         % (chu_vi_abc, p, q))

        dapan = '\\shortans[0]{$%s$}\n' % chu_vi_abc

        loigiai = ('''Từ giả thiết $\\dfrac{BM}{MC} = \\dfrac{%s}{%s}$, ta suy ra $\\dfrac{BM}{BC} = \\dfrac{%s}{%s + %s} = \\dfrac{%s}{%s}$ và $\\dfrac{MC}{BC} = \\dfrac{%s}{%s + %s} = \\dfrac{%s}{%s}$.\\\\
Vì $MP // AC$ nên $\\triangle PBM \\backsim \\triangle ABC$ theo tỉ số đồng dạng $k_1 = \\dfrac{BM}{BC} = \\dfrac{%s}{%s}$.\\\\
Do tỉ số chu vi của hai tam giác đồng dạng bằng tỉ số đồng dạng nên chu vi $\\triangle PBM$ là:\\\\
$C_{PBM} = \\dfrac{%s}{%s} \\cdot C_{ABC}$.\\\\
Tương tự, vì $MN // AB$ nên $\\triangle NMC \\backsim \\triangle ABC$ theo tỉ số đồng dạng $k_2 = \\dfrac{MC}{BC} = \\dfrac{%s}{%s}$.\\\\
Suy ra chu vi $\\triangle NMC$ là:\\\\
$C_{NMC} = \\dfrac{%s}{%s} \\cdot C_{ABC}$.\\\\
Vậy tổng chu vi của hai tam giác $\\triangle PBM$ và $\\triangle NMC$ bằng:\\\\
$C_{PBM} + C_{NMC} = \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right) \\cdot C_{ABC} = 1 \\cdot %s = %s\\text{ (cm)}$.'''
                   % (p, q, p, p, q, p, p + q, q, p, q, q, p + q,
                      p, p + q, p, p + q,
                      q, p + q, q, p + q,
                      p, p + q, q, p + q, chu_vi_abc, chu_vi_abc))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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
def bt_dang8_p3_b2_c9_hh8(self):
    # Dạng 8: Tính độ dài đoạn thẳng trong hình bình hành nhờ tam giác đồng dạng (g.g)
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        p, q = random.choice([(1, 3), (1, 4), (2, 3), (2, 5), (3, 4)])
        m1 = random.choice([2, 3, 4])
        m2 = random.choice([2, 3, 4])
        ae = p * m1
        ad = q * m1
        ed = ae + ad
        bf = q * m2
        af = p * m2
        ab = af + bf

        noidungcauhoi = ('''Cho hình bình hành $ABCD$ có $AD = %s\\text{ cm}$, $AB = %s\\text{ cm}$. Trên tia đối của tia $DA$ lấy điểm $E$ sao cho $AE = %s\\text{ cm}$. Đường thẳng $EC$ cắt cạnh $AB$ tại $F$ (như hình vẽ). Tính độ dài đoạn thẳng $BF$ (đơn vị: $\\text{cm}$).
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\coordinate (D) at (0,0);
    \\coordinate (C) at (4.2,0);
    \\coordinate (A) at (1.2,2.2);
    \\coordinate (B) at (5.4,2.2);
    \\coordinate (E) at ($(D)!1.45!(A)$);
    \\coordinate (F) at (intersection of E--C and A--B);
    \\draw[line width=1pt] (D)--(C)--(B)--(A)--cycle (A)--(E)--(C);
    \\fill (A) circle (1pt) node[left] {$A$};
    \\fill (B) circle (1pt) node[right] {$B$};
    \\fill (C) circle (1pt) node[below right] {$C$};
    \\fill (D) circle (1pt) node[below left] {$D$};
    \\fill (E) circle (1pt) node[above] {$E$};
    \\fill (F) circle (1pt) node[above] {$F$};
\\end{tikzpicture}
\\end{center}'''
                         % (ad, ab, ae))

        dapan = '\\shortans[0]{$%s$}\n' % bf

        loigiai = ('''Vì $ABCD$ là hình bình hành nên $BC = AD = %s\\text{ cm}$ và $AB // CD$, $AD // BC$.\\\\
Vì $E$ thuộc tia đối của tia $DA$ nên $ED = EA + AD = %s + %s = %s\\text{ (cm)}$ và $AE // BC$.\\\\
Xét $\\triangle EAF$ và $\\triangle CBF$ có:\\\\
- $\\widehat{EFA} = \\widehat{CFB}$ (hai góc đối đỉnh);\\\\
- $\\widehat{EAF} = \\widehat{CBF}$ (hai góc so le trong do $AE // BC$).\\\\
Do đó $\\triangle EAF \\backsim \\triangle CBF$ (góc -- góc).\\\\
Suy ra $\\dfrac{AF}{BF} = \\dfrac{AE}{BC} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Mà $AF + BF = AB = %s\\text{ cm}$ nên ta có:\\\\
$\\dfrac{AF}{%s} = \\dfrac{BF}{%s} = \\dfrac{AF + BF}{%s + %s} = \\dfrac{%s}{%s} = %s$.\\\\
Vậy $BF = %s \\cdot %s = %s\\text{ (cm)}$.'''
                   % (ad, ae, ad, ed, ae, ad, p, q, ab,
                      p, q, p, q, ab, p + q, m2, q, m2, bf))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

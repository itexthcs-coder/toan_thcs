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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D

def fmt_vn(val):
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.denominator in (2, 4, 5, 8, 10, 16, 20, 25, 40, 50, 100):
            s = f"{float(val):g}".replace('.', ',')
            return s
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    if isinstance(val, (float, Decimal)):
        s = f"{val:g}".replace('.', ',')
        return s
    return str(val)

def bt_dang9_p4_b4_c9_hh8(self):
    # Dạng 9: Bài toán quỹ tích / tỉ số khoảng cách không đổi qua điểm cố định
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        oa = random.choice([4, 6, 8, 10])
        ob = random.choice([6, 9, 12, 15])
        om = random.choice([8, 10, 12, 16])
        while om == ob:
            om = random.choice([8, 10, 12, 16])
        bm = abs(om - ob)
        ti_so = Fraction(oa, bm)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (X) at (5,0);\n'
            '\\coordinate (Y) at (3.8,3.2);\n'
            '\\coordinate (A) at (2.2,0);\n'
            '\\coordinate (B) at (1.5,1.26);\n'
            '\\coordinate (M) at (3.0,2.52);\n'
            '\\coordinate (K) at ($(A)!(O)!(M)$);\n'
            '\\coordinate (H) at ($(A)!(B)!(M)$);\n'
            '\\draw[line width=1pt] (O)--(X) (O)--(Y) ($(A)!-0.3!(M)$)--($(A)!1.3!(M)$);\n'
            '\\draw[line width=1pt, dashed] (O)--(K) (B)--(H);\n'
            '\\fill (O) circle (1pt) node[below left] {$O$};\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (M) circle (1pt) node[above left] {$M$};\n'
            '\\fill (K) circle (1pt) node[below left] {$K$};\n'
            '\\fill (H) circle (1pt) node[right] {$H$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho góc nhọn $xOy$. Trên tia $Ox$ lấy điểm $A$ cố định với $OA = %s\\text{ cm}$, trên tia $Oy$ lấy điểm $B$ cố định với $OB = %s\\text{ cm}$. Một đường thẳng $d$ đi qua $A$ cắt tia $Oy$ tại điểm $M$ (khác $O$ và $B$). Kẻ $OK \\perp d$ tại $K$ và $BH \\perp d$ tại $H$.\\\\
a) Chứng minh $\\Delta OKA \\backsim \\Delta BHM$.\\\\
b) Biết $OM = %s\\text{ cm}$, hãy tính tỉ số $\\dfrac{OK}{BH}$.'''
            % (oa, ob, om)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Xét hai trường hợp vị trí của $M$ trên tia $Oy$:\\\\
- Nếu $M$ nằm giữa $O$ và $B$ thì $\\widehat{OAK}$ và $\\widehat{BMH}$ là hai góc đối đỉnh nên $\\widehat{OAK} = \\widehat{BMH}$.\\\\
- Nếu $B$ nằm giữa $O$ và $M$ thì $\\widehat{OAK}$ và $\\widehat{BMH}$ là hai góc đồng vị (do $OK // BH$ vì cùng vuông góc với $d$) nên $\\widehat{OAK} = \\widehat{BMH}$.\\\\
Xét hai tam giác vuông $\\Delta OKA$ (vuông tại $K$) và $\\Delta BHM$ (vuông tại $H$) có $\\widehat{OAK} = \\widehat{BMH}$.\\\\
Vậy $\\Delta OKA \\backsim \\Delta BHM$ (một cặp góc nhọn bằng nhau).
\\item Vì $B$ và $M$ cùng nằm trên tia $Oy$ với $OB = %s\\text{ cm}$ và $OM = %s\\text{ cm}$ nên độ dài đoạn thẳng $BM$ là:\\\\
$BM = |OM - OB| = |%s - %s| = %s\\text{ (cm)}$.\\\\
Từ $\\Delta OKA \\backsim \\Delta BHM$ (chứng minh ở câu a), ta suy ra tỉ số các cạnh tương ứng:\\\\
$\\dfrac{OK}{BH} = \\dfrac{OA}{BM} = \\dfrac{%s}{%s} = %s$.
\\end{enumEX}'''
            % (hinh_ve, ob, om, om, ob, bm, oa, bm, fmt_vn(ti_so))
        )

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

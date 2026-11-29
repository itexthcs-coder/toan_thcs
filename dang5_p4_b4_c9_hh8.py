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

def bt_dang5_p4_b4_c9_hh8(self):
    # Dạng 5: Hai tia vuông góc cùng phía và tam giác vuông đồng dạng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        oa = random.choice([4, 6, 8, 10])
        ab = 2 * oa
        am = random.choice([2, 3, 4, 5])
        bn = Fraction(oa * oa, am)
        mn = am + bn

        s_bn = fmt_vn(bn)
        s_mn = fmt_vn(mn)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (5,0);\n'
            '\\coordinate (O) at (2.5,0);\n'
            '\\coordinate (M) at (0,1.6);\n'
            '\\coordinate (N) at (5,3.9);\n'
            '\\draw[line width=1pt] (A)--(B) (A)--(0,3.2) (B)--(5,4.5) (O)--(M) (O)--(N) (M)--(N);\n'
            '\\draw (A) rectangle ($(A)+(0.22,0.22)$);\n'
            '\\draw (B) rectangle ($(B)+(-0.22,0.22)$);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\fill (O) circle (1pt) node[below] {$O$};\n'
            '\\fill (M) circle (1pt) node[left] {$M$};\n'
            '\\fill (N) circle (1pt) node[right] {$N$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho đoạn thẳng $AB = %s\\text{ cm}$ có trung điểm $O$. Trên cùng một nửa mặt phẳng bờ $AB$, vẽ hai tia $Ax, By$ cùng vuông góc với $AB$. Lấy điểm $M$ thuộc tia $Ax$ sao cho $AM = %s\\text{ cm}$. Đường thẳng qua $O$ vuông góc với $OM$ cắt tia $By$ tại $N$.\\\\
a) Chứng minh $\\Delta OAM \\backsim \\Delta NBO$.\\\\
b) Tính độ dài đoạn thẳng $BN$ và chứng minh $MN = AM + BN$.'''
            % (ab, am)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Vì $OM \\perp ON$ tại $O$ nên $\\widehat{MON} = 90^\\circ$, suy ra $\\widehat{AOM} + \\widehat{BON} = 180^\\circ - 90^\\circ = 90^\\circ$.\\\\
Trong $\\Delta OAM$ vuông tại $A$ có $\\widehat{AOM} + \\widehat{AMO} = 90^\\circ$.\\\\
Do đó $\\widehat{AMO} = \\widehat{BON}$ (cùng phụ với $\\widehat{AOM}$).\\\\
Xét hai tam giác vuông $\\Delta OAM$ (vuông tại $A$) và $\\Delta NBO$ (vuông tại $B$) có $\\widehat{AMO} = \\widehat{BON}$.\\\\
Vậy $\\Delta OAM \\backsim \\Delta NBO$ (một cặp góc nhọn bằng nhau).
\\item Vì $O$ là trung điểm của $AB$ nên $OA = OB = \\dfrac{AB}{2} = \\dfrac{%s}{2} = %s\\text{ (cm)}$.\\\\
Từ $\\Delta OAM \\backsim \\Delta NBO$ suy ra $\\dfrac{OA}{NB} = \\dfrac{AM}{BO} \\Rightarrow BN = \\dfrac{OA \\cdot OB}{AM} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (cm)}$.\\\\
Cũng từ $\\Delta OAM \\backsim \\Delta NBO$ ta có $\\dfrac{OM}{NO} = \\dfrac{OA}{NB} = \\dfrac{OB}{NB}$ (vì $OA = OB$).\\\\
Xét hai tam giác vuông $\\Delta MON$ (vuông tại $O$) và $\\Delta OBN$ (vuông tại $B$) có $\\dfrac{OM}{OB} = \\dfrac{ON}{BN}$ nên $\\Delta MON \\backsim \\Delta OBN$ (hai cạnh góc vuông tỉ lệ).\\\\
Suy ra $\\widehat{ONM} = \\widehat{BNO}$. Kẻ $OH \\perp MN$ tại $H$, chứng minh được $\\Delta OHN = \\Delta OBN$ (cạnh huyền - góc nhọn) $\\Rightarrow HN = BN$ và $\\Delta OHM = \\Delta OAM \\Rightarrow HM = AM$.\\\\
Vậy $MN = HM + HN = AM + BN = %s + %s = %s\\text{ (cm)}$.
\\end{enumEX}'''
            % (hinh_ve, ab, oa, oa, oa, am, s_bn, am, s_bn, s_mn)
        )

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

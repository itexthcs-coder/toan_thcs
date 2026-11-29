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
def bt_dang16_p3_b2_c9_hh8(self):
    # Dạng 16 (Ứng dụng thực tế): Đo chiều cao vật thể bằng gương phẳng (g.g)
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        k = random.choice([6, 8, 9, 10])
        cd_cm = random.choice([12, 15, 16, 18])
        ed_cm = random.choice([15, 16, 17, 18])
        cd = Decimal(cd_cm) / Decimal(10)
        ed = Decimal(ed_cm) / Decimal(10)
        bc = cd * Decimal(k)
        ab = ed * Decimal(k)

        cd_str = format_vn(float(cd))
        ed_str = format_vn(float(ed))
        bc_str = format_vn(float(bc))
        ab_str = format_vn(float(ab))

        noidungcauhoi = ('''Để đo chiều cao của một cột điện $AB$ dựng thẳng đứng trên mặt đất phẳng, bạn Nam đặt một chiếc gương phẳng nằm ngang trên mặt đất tại điểm $C$ cách chân cột điện $B$ một khoảng $BC = %s\\text{ m}$. Nam lùi ra xa gương theo tia đối của tia $CB$ đến vị trí $D$ cách gương $CD = %s\\text{ m}$ thì nhìn thấy đỉnh cột điện $A$ qua gương (như hình vẽ). Biết khoảng cách từ mắt bạn Nam đến mặt đất là $ED = %s\\text{ m}$ và góc tới bằng góc phản xạ ($\\widehat{ACB} = \\widehat{ECD}$). Tính chiều cao $AB$ của cột điện (đơn vị: mét).
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\coordinate (B) at (0,0);
    \\coordinate (A) at (0,3.2);
    \\coordinate (C) at (3.6,0);
    \\coordinate (D) at (5.2,0);
    \\coordinate (E) at (5.2,1.4);
    \\draw[line width=1pt] (B)--(D) (B)--(A) (D)--(E) (A)--(C)--(E);
    \\fill (A) circle (1pt) node[above] {$A$};
    \\fill (B) circle (1pt) node[below] {$B$};
    \\fill (C) circle (1pt) node[below] {$C$};
    \\fill (D) circle (1pt) node[below] {$D$};
    \\fill (E) circle (1pt) node[above] {$E$};
\\end{tikzpicture}
\\end{center}'''
                         % (bc_str, cd_str, ed_str))

        dapan = '\\shortans[0]{$%s$}\n' % ab_str

        loigiai = ('''Vì cột điện $AB$ và người đứng $ED$ đều vuông góc với mặt đất nên $\\widehat{ABC} = \\widehat{EDC} = 90^\\circ$.\\\\
Xét $\\triangle ABC$ và $\\triangle EDC$ có:\\\\
- $\\widehat{ABC} = \\widehat{EDC} = 90^\\circ$;\\\\
- $\\widehat{ACB} = \\widehat{ECD}$ (góc tới bằng góc phản xạ).\\\\
Do đó $\\triangle ABC \\backsim \\triangle EDC$ (góc -- góc).\\\\
Suy ra $\\dfrac{AB}{ED} = \\dfrac{BC}{CD}$.\\\\
Vậy chiều cao $AB$ của cột điện là:\\\\
$AB = \\dfrac{ED \\cdot BC}{CD} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (m)}$.'''
                   % (ed_str, bc_str, cd_str, ab_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

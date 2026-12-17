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



def fmt_num(val):
    if isinstance(val, Decimal):
        val = float(val)
    if abs(val - round(val)) < 1e-9:
        return str(int(round(val)))
    s = ("%.2f" % val).rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang18_p3_b4_c9_hh7(self):
    k = random.choice([1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0])
    ab = 15 * k
    bc = 24 * k
    am = 9 * k
    half_bc = 12 * k
    p_half = 27 * k
    S = half_bc * am
    im = 4 * k
    gm = 3 * k
    ig = k

    ab_s = fmt_num(ab)
    bc_s = fmt_num(bc)
    am_s = fmt_num(am)
    S_s = fmt_num(S)
    p_s = fmt_num(p_half)
    im_s = fmt_num(im)
    gm_s = fmt_num(gm)
    ig_s = fmt_num(ig)

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (7.2,0);\n'
        '\\coordinate (M) at (3.6,0);\n'
        '\\coordinate (A) at (3.6,2.7);\n'
        '\\coordinate (G) at (3.6,0.9);\n'
        '\\coordinate (I) at (3.6,1.2);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt] (A)--(M);\n'
        '\\draw[line width=1pt, dashed] (B)--(I) (C)--(I);\n'
        '\\draw[line width=0.8pt] (M) rectangle ++(0.22,0.22);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (G) circle (1pt) node[left] {$G$};\n'
        '\\fill (I) circle (1pt) node[right] {$I$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
    )

    noidungcauhoi = (
        '''Một khung mái nhà bằng thép có mặt cắt dạng tam giác cân $ABC$ tại $A$ với hai thanh kèo $AB = AC = %s\\text{ dm}$, thanh xà ngang $BC = %s\\text{ dm}$ và thanh chống đứng $AM = %s\\text{ dm}$ ($M$ là trung điểm của $BC$, như hình vẽ). Kỹ sư gắn đèn trang trí tại trọng tâm $G$ và đặt cảm biến tại giao điểm $I$ của ba đường phân giác trong $\\Delta ABC$.
%sKhoảng cách $IG$ giữa đèn trang trí và cảm biến bằng bao nhiêu dm?'''
        % (ab_s, bc_s, am_s, tikz_code)
    )
    dapan = '\\shortans[0]{$%s$}\n' % ig_s
    loigiai = (
        '''Xét $\\Delta ABM$ và $\\Delta ACM$ có $AB = AC$, $MB = MC$, $AM$ chung nên $\\Delta ABM = \\Delta ACM$ (c.c.c).\\\\
Suy ra $\\widehat{AMB} = \\widehat{AMC} = 90^\\circ$ (nên $AM \\perp BC$) và $AM$ là đường phân giác của $\\widehat{BAC}$.\\\\
Do đó cả trọng tâm $G$ và giao điểm ba đường phân giác $I$ cùng nằm trên đoạn thẳng $AM$.\\\\
Diện tích $\\Delta ABC$ là $S_{\\Delta ABC} = \\dfrac{1}{2}AM \\cdot BC = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ dm}^2$.\\\\
Vì $I$ cách đều ba cạnh một khoảng bằng $IM$ (do $IM \\perp BC$) nên ta có:\\\\
$S_{\\Delta ABC} = \\dfrac{1}{2}IM \\cdot (AB + BC + CA) \\Rightarrow %s = \\dfrac{1}{2}IM \\cdot (%s + %s + %s) = %s \\cdot IM$.\\\\
Suy ra $IM = \\dfrac{%s}{%s} = %s\\text{ dm}$.\\\\
Mặt khác, $G$ là trọng tâm nên $GM = \\dfrac{1}{3}AM = \\dfrac{%s}{3} = %s\\text{ dm}$.\\\\
Vậy khoảng cách $IG = IM - GM = %s - %s = %s\\text{ dm}$.'''
        % (am_s, bc_s, S_s, S_s, ab_s, bc_s, ab_s, p_s, S_s, p_s, im_s, am_s, gm_s, im_s, gm_s, ig_s)
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content

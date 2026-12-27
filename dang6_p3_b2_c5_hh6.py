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

def bt_dang6_p3_b2_c5_hh6(self):
    # Dạng 6: Đường thẳng qua tâm đối xứng O cắt hình thoi chia thành hai tứ giác, tính chu vi hoặc cạnh (TikZ)
    a = random.choice([8, 9, 10, 11, 12, 14, 15, 16])
    p_thoi = 4 * a
    mn = random.choice([4, 5, 6, 7, 8, 9])
    while mn >= 2 * a:
        mn = 6
    am_x2 = random.choice([4, 5, 6, 7, 8, 9])
    while am_x2 >= 2 * a:
        am_x2 = 5
    am_dec = Decimal(am_x2) / Decimal(2)
    def fmt(d):
        s = format(d.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    am_str = fmt(am_dec)
    cv_nua = 2 * a + mn
    kq_str = str(cv_nua)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (C) at (3.2,0);\n'
        '\\coordinate (B) at (4.4,2.4);\n'
        '\\coordinate (A) at (1.2,2.4);\n'
        '\\coordinate (O) at (2.2,1.2);\n'
        '\\coordinate (M) at (2.3,2.4);\n'
        '\\coordinate (N) at (2.1,0);\n'
        '\\fill[black!12] (A)--(M)--(N)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (A)--(C) (B)--(D);\n'
        '\\draw[line width=1.1pt] (M)--(N);\n'
        '\\fill (O) circle (1.2pt) node[left=2pt] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (M) circle (1pt) node[above] {$M$};\n'
        '\\fill (N) circle (1pt) node[below] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình thoi $ABCD$ có chu vi bằng $%s\\text{ cm}$ và tâm đối xứng $O$. Đường thẳng đi qua $O$ cắt hai cạnh đối $AB, CD$ lần lượt tại $M, N$ sao cho $AM = %s\\text{ cm}$ và $MN = %s\\text{ cm}$ (như hình vẽ). Chu vi tứ giác $AMND$ bằng bao nhiêu xăng-ti-mét?\n%s'
        % (p_thoi, am_str, mn, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    mb_dec = Decimal(a) - am_dec
    mb_str = fmt(mb_dec)
    loigiai = (
        'Cạnh của hình thoi $ABCD$ là: $AB = AD = \\dfrac{%s}{4} = %s\\text{ (cm)}$.\\\\'
        'Khi quay hình thoi một nửa vòng quanh tâm đối xứng $O$, đỉnh $A$ biến thành $C$, $B$ biến thành $D$ và đường thẳng $MN$ biến thành chính nó, suy ra $M$ biến thành $N$.\\\\'
        'Do đó $ND = MB = AB - AM = %s - %s = %s\\text{ (cm)}$ (tức là $AM + ND = AB = %s\\text{ cm}$).\\\\'
        'Chu vi tứ giác $AMND$ là: $AM + MN + ND + DA = (AM + ND) + AD + MN = %s + %s + %s = %s\\text{ (cm)}$.\\\\'
        'Vậy đáp án là $%s$.'
        % (p_thoi, a, a, am_str, mb_str, a, a, a, mn, kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

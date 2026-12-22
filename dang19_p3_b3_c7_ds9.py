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


def bt_dang19_p3_b3_c7_ds9(self):
    def fmt_vn(val):
        s = str(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        presets = [
            (10, 25, 40, 25),
            (15, 25, 40, 20),
            (10, 30, 45, 15),
            (15, 30, 35, 20),
            (10, 35, 40, 15),
            (15, 35, 35, 15),
            (20, 25, 40, 15),
            (10, 25, 45, 20),
        ]
        yA, yB, yC, yD = random.choice(presets)
        max_y = max(yA, yB, yC, yD)
        pA = round(yA * 2.8 / max_y, 2)
        pB = round(yB * 2.8 / max_y, 2)
        pC = round(yC * 2.8 / max_y, 2)
        pD = round(yD * 2.8 / max_y, 2)

        s1 = Decimal(str(yA + yB)) / Decimal('2')
        s2 = Decimal(str(yB + yC)) / Decimal('2')
        s3 = Decimal(str(yC + yD)) / Decimal('2')
        tong_s = s1 + s2 + s3
        kq_str = fmt_vn(tong_s)

        tikz_code = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[->, line width=1pt] (0,0) -- (5.2,0) node[below] {$x$};
\\draw[->, line width=1pt] (0,0) -- (0,3.3) node[left] {$y$};
\\draw[line width=1pt] (1,%s) -- (2,%s) -- (3,%s) -- (4,%s);
\\draw[dashed, line width=1pt] (1,0) -- (1,%s) (2,0) -- (2,%s) (3,0) -- (3,%s) (4,0) -- (4,%s);
\\fill (1,%s) circle (1pt) node[above left] {$A(1;%s)$};
\\fill (2,%s) circle (1pt) node[above left] {$B(2;%s)$};
\\fill (3,%s) circle (1pt) node[above] {$C(3;%s)$};
\\fill (4,%s) circle (1pt) node[above right] {$D(4;%s)$};
\\node[below] at (1,0) {$1$};
\\node[below] at (2,0) {$2$};
\\node[below] at (3,0) {$3$};
\\node[below] at (4,0) {$4$};
\\end{tikzpicture}
\\end{center}''' % (
            pA, pB, pC, pD,
            pA, pB, pC, pD,
            pA, yA, pB, yB, pC, yC, pD, yD
        ))

        noidungcauhoi = ('''Trên mặt phẳng tọa độ của biểu đồ tần số tương đối ghép nhóm dạng đoạn thẳng như hình vẽ dưới đây, bốn điểm liên tiếp là $A(1; %s)$, $B(2; %s)$, $C(3; %s)$, $D(4; %s)$:
%s
Diện tích của đa giác giới hạn bởi đường gấp khúc $ABCD$, trục hoành và hai đường thẳng đứng $x = 1$, $x = 4$ bằng bao nhiêu đơn vị diện tích?''' % (
            yA, yB, yC, yD, tikz_code
        ))

        loigiai = ('''Đa giác cần tính diện tích gồm ba hình thang vuông liên tiếp có chiều cao đều bằng $1$:
\\begin{itemize}
\\item Hình thang thứ nhất có hai đáy là $%s$ và $%s$: $S_1 = \\dfrac{(%s + %s) \\cdot 1}{2} = %s$.
\\item Hình thang thứ hai có hai đáy là $%s$ và $%s$: $S_2 = \\dfrac{(%s + %s) \\cdot 1}{2} = %s$.
\\item Hình thang thứ ba có hai đáy là $%s$ và $%s$: $S_3 = \\dfrac{(%s + %s) \\cdot 1}{2} = %s$.
\\end{itemize}
Vậy tổng diện tích của đa giác là: $S = %s + %s + %s = %s$ (đơn vị diện tích).''' % (
            yA, yB, yA, yB, fmt_vn(s1),
            yB, yC, yB, yC, fmt_vn(s2),
            yC, yD, yC, yD, fmt_vn(s3),
            fmt_vn(s1), fmt_vn(s2), fmt_vn(s3), kq_str
        ))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

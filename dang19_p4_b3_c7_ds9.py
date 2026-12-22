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


def bt_dang19_p4_b3_c7_ds9(self):
    def fmt_vn(val):
        return str(val).replace('.', ',')

    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        lop = random.choice(['9A', '9B', '9C', '9D', '9E'])
        n = random.choice([35, 40, 45, 50])
        while True:
            c1 = random.randint(2, n // 5)
            c2 = random.randint(n // 5, n // 3)
            c3 = random.randint(n // 3, n // 2)
            c4 = n - c1 - c2 - c3
            if c4 >= 3:
                rs = [
                    (Decimal(c * 100) / Decimal(n)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
                    for c in (c1, c2, c3, c4)
                ]
                if max(rs) <= Decimal('50.0'):
                    break

        sum_r = sum(rs)
        sum_r_str = fmt_vn(sum_r).rstrip('0').rstrip(',') if ',' in fmt_vn(sum_r) and fmt_vn(sum_r).endswith('0') else fmt_vn(sum_r)
        if sum_r == Decimal('100.0'):
            sum_comment = 'Tổng các tần số tương đối sau làm tròn là $%s\\%% + %s\\%% + %s\\%% + %s\\%% = 100\\%%$' % (
                fmt_vn(rs[0]), fmt_vn(rs[1]), fmt_vn(rs[2]), fmt_vn(rs[3])
            )
        else:
            sum_comment = 'Tổng các tần số tương đối sau làm tròn là $%s\\%% + %s\\%% + %s\\%% + %s\\%% = %s\\%%$ (sai khác nhẹ so với $100\\%%$ do làm tròn)' % (
                fmt_vn(rs[0]), fmt_vn(rs[1]), fmt_vn(rs[2]), fmt_vn(rs[3]), sum_r_str
            )

        ys = [round(float(r) * 3.5 / 50.0, 2) for r in rs]
        ops = [
            ('=' if (Decimal(c * 1000) % Decimal(n) == 0) else '\\approx')
            for c in (c1, c2, c3, c4)
        ]

        tikz_sol = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\draw[->, line width=1pt] (0,0) -- (6.2,0) node[below] {Điểm thi};
\\draw[->, line width=1pt] (0,0) -- (0,3.6) node[left] {Tần số tương đối (\\%%)};
\\foreach \\y/\\lbl in {0.7/10, 1.4/20, 2.1/30, 2.8/40, 3.5/50} {
    \\draw[line width=1pt] (-0.08,\\y) -- (0.08,\\y) node[left=4pt] {$\\lbl$};
}
\\draw[line width=1pt] (1.2, %s) -- (2.4, %s) -- (3.6, %s) -- (4.8, %s);
\\fill (1.2, %s) circle (1pt) node[above] {$%s\\%%$};
\\fill (2.4, %s) circle (1pt) node[above] {$%s\\%%$};
\\fill (3.6, %s) circle (1pt) node[above] {$%s\\%%$};
\\fill (4.8, %s) circle (1pt) node[above] {$%s\\%%$};
\\node[below] at (1.2,0) {$4$};
\\node[below] at (2.4,0) {$5,75$};
\\node[below] at (3.6,0) {$7,25$};
\\node[below] at (4.8,0) {$9$};
\\end{tikzpicture}
\\end{center}''' % (
            ys[0], ys[1], ys[2], ys[3],
            ys[0], fmt_vn(rs[0]),
            ys[1], fmt_vn(rs[1]),
            ys[2], fmt_vn(rs[2]),
            ys[3], fmt_vn(rs[3])
        ))

        noidungcauhoi = ('''Điểm thi thử môn Toán vào lớp $10$ (thang điểm $10$) của $%s$ học sinh lớp %s được thống kê như sau:
\\begin{center}
\\begin{tabular}{|l|c|c|c|c|}
\\hline
Điểm thi & $[3; 5)$ & $[5; 6,5)$ & $[6,5; 8)$ & $[8; 10]$ \\\\
\\hline
Số học sinh & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
a) Lập bảng tần số tương đối ghép nhóm cho mẫu số liệu trên (làm tròn kết quả đến hàng phần mười).\\\\
b) Nhận xét về tổng các tần số tương đối sau khi làm tròn và vẽ biểu đồ tần số tương đối ghép nhóm dạng đoạn thẳng minh họa bảng số liệu trên.''' % (
            n, lop, c1, c2, c3, c4
        ))

        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Tính tần số tương đối của từng nhóm (cỡ mẫu $n = %s$) và làm tròn đến hàng phần mười:
\\begin{itemize}
\\item $f_1 = \\dfrac{%s}{%s} \\cdot 100\\%% %s %s\\%%$; \\quad $f_2 = \\dfrac{%s}{%s} \\cdot 100\\%% %s %s\\%%$;
\\item $f_3 = \\dfrac{%s}{%s} \\cdot 100\\%% %s %s\\%%$; \\quad $f_4 = \\dfrac{%s}{%s} \\cdot 100\\%% %s %s\\%%$.
\\end{itemize}
Ta có bảng tần số tương đối ghép nhóm:
\\begin{center}
\\begin{tabular}{|l|c|c|c|c|}
\\hline
Điểm thi & $[3; 5)$ & $[5; 6,5)$ & $[6,5; 8)$ & $[8; 10]$ \\\\
\\hline
Giá trị đại diện & $4$ & $5,75$ & $7,25$ & $9$ \\\\
\\hline
Tần số tương đối & $%s\\%%$ & $%s\\%%$ & $%s\\%%$ & $%s\\%%$ \\\\
\\hline
\\end{tabular}
\\end{center}
\\item %s. Biểu đồ tần số tương đối ghép nhóm dạng đoạn thẳng:
%s
\\end{enumEX}''' % (
            n,
            c1, n, ops[0], fmt_vn(rs[0]),
            c2, n, ops[1], fmt_vn(rs[1]),
            c3, n, ops[2], fmt_vn(rs[2]),
            c4, n, ops[3], fmt_vn(rs[3]),
            fmt_vn(rs[0]), fmt_vn(rs[1]), fmt_vn(rs[2]), fmt_vn(rs[3]),
            sum_comment, tikz_sol
        ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

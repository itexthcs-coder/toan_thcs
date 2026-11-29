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
from mpl_toolkits.mplot3d import Axes3D


def bt_dang3_p4_b5_c9_hh8(self):
    # Dạng 3: Dựng hình đồng dạng phối cảnh qua trung điểm và trọng tâm
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        p_abc = random.choice([18, 24, 30, 36])
        p_mnp = p_abc // 2

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (5,0);\n'
            '\\coordinate (A) at (1.8,3.6);\n'
            '\\coordinate (M) at ($(B)!0.5!(C)$);\n'
            '\\coordinate (N) at ($(A)!0.5!(C)$);\n'
            '\\coordinate (P) at ($(A)!0.5!(B)$);\n'
            '\\coordinate (G) at (intersection of A--M and B--N);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt] (M)--(N)--(P)--cycle;\n'
            '\\draw[line width=1pt, dashed] (A)--(M) (B)--(N) (C)--(P);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (M) circle (1pt) node[below] {$M$};\n'
            '\\fill (N) circle (1pt) node[above right] {$N$};\n'
            '\\fill (P) circle (1pt) node[above left] {$P$};\n'
            '\\fill (G) circle (1pt) node[below right] {$G$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác $ABC$ bất kì có chu vi bằng $%s\\text{ cm}$ và trọng tâm $G$. '
            'Gọi $M, N, P$ lần lượt là trung điểm của các cạnh $BC, CA, AB$.\\\n'
            'a) Chứng minh rằng $\\Delta MNP$ là hình đồng dạng phối cảnh của $\\Delta ABC$, xác định tâm phối cảnh và tỉ số đồng dạng.\\\n'
            'b) Tính chu vi của tam giác $MNP$.\n%s'
            % (p_abc, tikz_code)
        )

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $M, N, P$ lần lượt là trung điểm của $BC, CA, AB$ nên $AM, BN, CP$ là ba đường trung tuyến của $\\Delta ABC$ và cùng đồng quy tại trọng tâm $G$.\\\n'
            'Theo tính chất trọng tâm của tam giác, ta có: $GM = \\frac{1}{2}GA$, $GN = \\frac{1}{2}GB$, $GP = \\frac{1}{2}GC$ '
            '(và các điểm $M, N, P$ lần lượt nằm trên các tia đối của tia $GA, GB, GC$).\\\n'
            'Mặt khác, $MN, NP, PM$ là các đường trung bình của $\\Delta ABC$ nên $MN = \\frac{1}{2}AB$, $NP = \\frac{1}{2}BC$, $PM = \\frac{1}{2}CA$.\\\n'
            'Do đó $\\Delta MNP$ là hình thu nhỏ (đồng dạng phối cảnh) của $\\Delta ABC$ với tâm phối cảnh là trọng tâm $G$ và tỉ số đồng dạng $k = \\frac{1}{2}$.\n'
            '\\item Vì $\\Delta MNP \\backsim \\Delta ABC$ theo tỉ số đồng dạng $k = \\frac{1}{2}$ nên chu vi của $\\Delta MNP$ bằng $\\frac{1}{2}$ chu vi của $\\Delta ABC$:\\\n'
            '$C_{MNP} = \\frac{1}{2} C_{ABC} = \\frac{1}{2} \\cdot %s = %s\\text{ cm}$.\n'
            '\\end{enumEX}'
            % (p_abc, p_mnp)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n' +
        '\\loigiai{\n' + str(loigiai) + '}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

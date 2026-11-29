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


def bt_dang12_p4_b5_c9_hh8(self):
    # Dạng 12: Tỉ số đồng dạng của hai tam giác tạo bởi các đường trung tuyến
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        p_abc = random.choice([21, 27, 33, 39])
        p_gmn = p_abc // 3

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (6,0);\n'
            '\\coordinate (A) at (2.1,3.6);\n'
            '\\coordinate (D) at ($(B)!0.5!(C)$);\n'
            '\\coordinate (G) at ($(A)!0.6667!(D)$);\n'
            '\\coordinate (M) at (2,0);\n'
            '\\coordinate (N) at (3.3,0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt] (G)--(M) (G)--(N);\n'
            '\\draw[line width=1pt, dashed] (A)--(D);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\fill (G) circle (1pt) node[above right] {$G$};\n'
            '\\fill (M) circle (1pt) node[below] {$M$};\n'
            '\\fill (N) circle (1pt) node[below] {$N$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác $ABC$ có chu vi bằng $%s\\text{ cm}$ và đường trung tuyến $AD$. Gọi $G$ là trọng tâm của $\\Delta ABC$. '
            'Từ $G$ kẻ các đường thẳng lần lượt song song với $AB$ và $AC$, cắt $BC$ theo thứ tự tại $M$ và $N$.\\\n'
            'a) Chứng minh $\\Delta GMN \\backsim \\Delta ABC$ và tìm tỉ số đồng dạng.\\\n'
            'b) Tính chu vi của $\\Delta GMN$.\n%s'
            % (p_abc, tikz_code)
        )

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $GM // AB$ nên $\\widehat{GMN} = \\widehat{ABC}$ (hai góc đồng vị).\\\n'
            'Vì $GN // AC$ nên $\\widehat{GNM} = \\widehat{ACB}$ (hai góc đồng vị).\\\n'
            'Xét $\\Delta GMN$ và $\\Delta ABC$ có $\\widehat{GMN} = \\widehat{ABC}$ và $\\widehat{GNM} = \\widehat{ACB}$ nên $\\Delta GMN \\backsim \\Delta ABC$ (góc - góc).\\\n'
            'Vì $G$ là trọng tâm của $\\Delta ABC$ và $AD$ là đường trung tuyến nên $\\frac{GD}{AD} = \\frac{1}{3}$.\\\n'
            'Xét $\\Delta ABD$ có $GM // AB$, theo hệ quả định lí Thalès ta có: $\\frac{GM}{AB} = \\frac{GD}{AD} = \\frac{1}{3}$.\\\n'
            'Vậy tỉ số đồng dạng của $\\Delta GMN$ và $\\Delta ABC$ là $k = \\frac{1}{3}$.\n'
            '\\item Tỉ số chu vi của hai tam giác đồng dạng bằng tỉ số đồng dạng nên:\\\n'
            '$\\frac{C_{GMN}}{C_{ABC}} = k = \\frac{1}{3} \\Rightarrow C_{GMN} = \\frac{1}{3} \\cdot %s = %s\\text{ cm}$.\n'
            '\\end{enumEX}'
            % (p_abc, p_gmn)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n' +
        '\\loigiai{\n' + str(loigiai) + '}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

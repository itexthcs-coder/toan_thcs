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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang14_p4_b3_c4_hh7(self):
    # Dạng 14: So sánh độ dài đoạn thẳng gián tiếp qua hai tam giác bằng nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        len_AB = random.randint(5, 11)
        len_AH = random.randint(3, 8)
        len_BH = random.randint(2, 6)

        tikz_code = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (0,2.4);\n"
            "\\coordinate (B) at (-2,0);\n"
            "\\coordinate (C) at (2.4,0);\n"
            "\\coordinate (M) at ($(B)!0.5!(C)$);\n"
            "\\coordinate (D) at ($(A)!2!(M)$);\n"
            "\\coordinate (H) at (0,0);\n"
            "\\coordinate (K) at (0.4,0);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D) (D)--(C) (A)--(H) (D)--(K);\n"
            "\\fill (A) circle (1pt) node[above] {$A$};\n"
            "\\fill (B) circle (1pt) node[left] {$B$};\n"
            "\\fill (C) circle (1pt) node[right] {$C$};\n"
            "\\fill (M) circle (1pt) node[above right] {$M$};\n"
            "\\fill (D) circle (1pt) node[below] {$D$};\n"
            "\\fill (H) circle (1pt) node[below left] {$H$};\n"
            "\\fill (K) circle (1pt) node[above right] {$K$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho $\\Delta ABC$ có $AB = %s\\text{ cm}$ và $M$ là trung điểm của cạnh $BC$. Trên tia đối của tia $MA$ lấy điểm $D$ sao cho $MD = MA$. \\\\*
            a) Chứng minh rằng $\\Delta ABM = \\Delta DCM$ và tính độ dài đoạn thẳng $CD$. \\\\*
            b) Kẻ $AH \\perp BC$ ($H \\in BC$) và $DK \\perp BC$ ($K \\in BC$). Chứng minh $AH = DK$ và tính độ dài $CK$ biết $AH = %s\\text{ cm}$ và $BH = %s\\text{ cm}$.
            %s'''
            % (len_AB, len_AH, len_BH, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Xét $\\Delta ABM$ và $\\Delta DCM$ có:\\\\*
            $MB = MC$ (vì $M$ là trung điểm của $BC$);\\\\*
            $\\widehat{AMB} = \\widehat{DMC}$ (hai góc đối đỉnh);\\\\*
            $MA = MD$ (theo giả thiết).\\\\*
            Vậy $\\Delta ABM = \\Delta DCM$ (c.g.c).\\\\*
            Suy ra $CD = AB = %s\\text{ cm}$ (hai cạnh tương ứng).
            \\item Từ $\\Delta ABM = \\Delta DCM$ suy ra $\\widehat{ABM} = \\widehat{DCM}$ (hai góc tương ứng), hay $\\widehat{HBM} = \\widehat{KCM}$.\\\\*
            Vì $AH \\perp BC$ và $DK \\perp BC$ nên $\\widehat{AHB} = \\widehat{DKC} = 90^\\circ$.\\\\*
            Xét $\\Delta AHB$ và $\\Delta DKC$ có:\\\\*
            $\\widehat{AHB} = \\widehat{DKC} = 90^\\circ$;\\\\*
            $\\widehat{HAB} = 90^\\circ - \\widehat{HBM} = 90^\\circ - \\widehat{KCM} = \\widehat{KDC}$;\\\\*
            $AB = CD$ (chứng minh ở câu a).\\\\*
            Vậy $\\Delta AHB = \\Delta DKC$ (g.c.g).\\\\*
            Suy ra $DK = AH = %s\\text{ cm}$ và $CK = BH = %s\\text{ cm}$ (các cạnh tương ứng).
            \\end{enumEX}'''
            % (len_AB, len_AH, len_BH)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\loigiai{\n' +
        str(loigiai) + '\n}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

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

def bt_dang9_p4_b3_c4_hh7(self):
    # Dạng 9: Tổng hợp g.c.g và c.g.c trong tứ giác có các cặp cạnh đối song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        len_AB = random.randint(6, 12)
        len_BC = random.randint(4, 9)
        len_OM = random.randint(2, 5)

        tikz_code = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (-1.5,1.5);\n"
            "\\coordinate (B) at (2.5,1.5);\n"
            "\\coordinate (D) at (-2.5,-1.5);\n"
            "\\coordinate (C) at (1.5,-1.5);\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (M) at ($(A)!0.35!(D)$);\n"
            "\\coordinate (N) at ($(C)!0.35!(B)$);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C) (B)--(D) (M)--(N);\n"
            "\\fill (A) circle (1pt) node[above left] {$A$};\n"
            "\\fill (B) circle (1pt) node[above right] {$B$};\n"
            "\\fill (C) circle (1pt) node[below right] {$C$};\n"
            "\\fill (D) circle (1pt) node[below left] {$D$};\n"
            "\\fill (O) circle (1pt) node[above] {$O$};\n"
            "\\fill (M) circle (1pt) node[left] {$M$};\n"
            "\\fill (N) circle (1pt) node[right] {$N$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho tứ giác $ABCD$ có $AB // CD$, $AD // BC$, $AB = %s\\text{ cm}$ và $BC = %s\\text{ cm}$. Gọi $O$ là giao điểm của hai đường chéo $AC$ và $BD$. \\\\*
            a) Chứng minh $\\Delta ABC = \\Delta CDA$, từ đó tính độ dài $CD$ và $AD$. \\\\*
            b) Chứng minh $\\Delta OAB = \\Delta OCD$. \\\\*
            c) Một đường thẳng đi qua $O$ cắt $AD$ tại $M$ và cắt $BC$ tại $N$. Chứng minh $OM = ON$ và tính $MN$ biết $OM = %s\\text{ cm}$.
            %s'''
            % (len_AB, len_BC, len_OM, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì $AB // CD$ nên $\\widehat{BAC} = \\widehat{DCA}$ (hai góc so le trong).\\\\*
            Vì $AD // BC$ nên $\\widehat{BCA} = \\widehat{DAC}$ (hai góc so le trong).\\\\*
            Xét $\\Delta ABC$ và $\\Delta CDA$ có: $\\widehat{BAC} = \\widehat{DCA}$, $AC$ là cạnh chung, $\\widehat{BCA} = \\widehat{DAC}$.\\\\*
            Vậy $\\Delta ABC = \\Delta CDA$ (g.c.g).\\\\*
            Suy ra $CD = AB = %s\\text{ cm}$ và $AD = BC = %s\\text{ cm}$ (các cạnh tương ứng).
            \\item Vì $AB // CD$ nên $\\widehat{OAB} = \\widehat{OCD}$ và $\\widehat{OBA} = \\widehat{ODC}$ (các cặp góc so le trong).\\\\*
            Xét $\\Delta OAB$ và $\\Delta OCD$ có: $\\widehat{OAB} = \\widehat{OCD}$, $AB = CD$ (chứng minh trên), $\\widehat{OBA} = \\widehat{ODC}$.\\\\*
            Vậy $\\Delta OAB = \\Delta OCD$ (g.c.g).
            \\item Từ $\\Delta OAB = \\Delta OCD$ suy ra $OA = OC$ (hai cạnh tương ứng).\\\\*
            Vì $AD // BC$ nên $\\widehat{OAM} = \\widehat{OCN}$ (hai góc so le trong).\\\\*
            Xét $\\Delta OAM$ và $\\Delta OCN$ có: $\\widehat{OAM} = \\widehat{OCN}$, $OA = OC$, $\\widehat{AOM} = \\widehat{CON}$ (đối đỉnh).\\\\*
            Vậy $\\Delta OAM = \\Delta OCN$ (g.c.g).\\\\*
            Suy ra $ON = OM = %s\\text{ cm}$ (hai cạnh tương ứng). Vì $O$ nằm giữa $M$ và $N$ nên $MN = OM + ON = %s + %s = %s\\text{ cm}$.
            \\end{enumEX}'''
            % (len_AB, len_BC, len_OM, len_OM, len_OM, 2 * len_OM)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\loigiai{\n' +
        str(loigiai) + '\n}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

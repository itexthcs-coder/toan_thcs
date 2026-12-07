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

def bt_dang8_p4_b3_c4_hh7(self):
    # Dạng 8: Kĩ thuật tạo thêm yếu tố phụ bằng cách kéo dài đoạn thẳng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        len_BC = random.choice([8, 10, 12, 14, 16])
        len_MN = len_BC // 2

        tikz_code = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (1.2,2.6);\n"
            "\\coordinate (B) at (0,0);\n"
            "\\coordinate (C) at (3.6,0);\n"
            "\\coordinate (M) at ($(A)!0.5!(B)$);\n"
            "\\coordinate (N) at ($(A)!0.5!(C)$);\n"
            "\\coordinate (P) at ($(M)!2!(N)$);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(P)--(C) (M)--(C);\n"
            "\\fill (A) circle (1pt) node[above] {$A$};\n"
            "\\fill (B) circle (1pt) node[below left] {$B$};\n"
            "\\fill (C) circle (1pt) node[below right] {$C$};\n"
            "\\fill (M) circle (1pt) node[left] {$M$};\n"
            "\\fill (N) circle (1pt) node[above right] {$N$};\n"
            "\\fill (P) circle (1pt) node[right] {$P$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho $\\Delta ABC$ có cạnh $BC = %s\\text{ cm}$. Gọi $M$ là trung điểm của $AB$, $N$ là trung điểm của $AC$. Trên tia đối của tia $NM$, lấy điểm $P$ sao cho $NP = NM$. \\\\*
            a) Chứng minh rằng $\\Delta ANM = \\Delta CNP$, từ đó suy ra $CP // AB$ và $CP = BM$. \\\\*
            b) Chứng minh rằng $\\Delta BMC = \\Delta PCM$, từ đó suy ra $MN // BC$ và tính độ dài đoạn thẳng $MN$.
            %s'''
            % (len_BC, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Xét $\\Delta ANM$ và $\\Delta CNP$ có:\\\\*
            $NA = NC$ (vì $N$ là trung điểm của $AC$);\\\\*
            $\\widehat{ANM} = \\widehat{CNP}$ (hai góc đối đỉnh);\\\\*
            $NM = NP$ (theo giả thiết).\\\\*
            Vậy $\\Delta ANM = \\Delta CNP$ (c.g.c).\\\\*
            Suy ra:\\\\*
            - $\\widehat{MAN} = \\widehat{PCN}$ (hai góc tương ứng). Mà hai góc này ở vị trí so le trong nên $CP // AB$.\\\\*
            - $CP = AM$ (hai cạnh tương ứng). Mặt khác $M$ là trung điểm của $AB$ nên $AM = BM$, do đó $CP = BM$.
            \\item Vì $CP // AB$ nên $\\widehat{BMC} = \\widehat{PCM}$ (hai góc so le trong).\\\\*
            Xét $\\Delta BMC$ và $\\Delta PCM$ có:\\\\*
            $BM = CP$ (chứng minh ở câu a);\\\\*
            $\\widehat{BMC} = \\widehat{PCM}$ (chứng minh trên);\\\\*
            $MC$ là cạnh chung.\\\\*
            Vậy $\\Delta BMC = \\Delta PCM$ (c.g.c).\\\\*
            Suy ra $\\widehat{MCB} = \\widehat{CMP}$ (hai góc tương ứng) và $MP = BC = %s\\text{ cm}$ (hai cạnh tương ứng).\\\\*
            Hai góc $\\widehat{MCB}$ và $\\widehat{CMP}$ ở vị trí so le trong bằng nhau nên $MP // BC$, hay $MN // BC$.\\\\*
            Vì $N$ nằm giữa $M$ và $P$ và $NM = NP$ nên $MN = \\dfrac{MP}{2} = \\dfrac{BC}{2} = \\dfrac{%s}{2} = %s\\text{ cm}$.
            \\end{enumEX}'''
            % (len_BC, len_BC, len_MN)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\loigiai{\n' +
        str(loigiai) + '\n}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content

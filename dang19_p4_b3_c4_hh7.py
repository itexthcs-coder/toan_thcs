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

def bt_dang19_p4_b3_c4_hh7(self):
    # Dạng 19: Bài toán thực tế đặt trạm phát sóng Wi-Fi tại giao điểm hai lối đi
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        len_OA = random.randint(25, 50)
        len_OC = random.randint(30, 55)
        len_AC = random.randint(40, 75)
        len_OM = random.randint(15, 35)

        tikz_code = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (A) at (-2.4,1.4);\n"
            "\\coordinate (B) at (2.4,-1.4);\n"
            "\\coordinate (C) at (-2.4,-1.4);\n"
            "\\coordinate (D) at (2.4,1.4);\n"
            "\\coordinate (M) at (-2.4,0.3);\n"
            "\\coordinate (N) at (2.4,-0.3);\n"
            "\\draw[line width=1pt] (A)--(B) (C)--(D) (A)--(C) (B)--(D) (M)--(N);\n"
            "\\fill (O) circle (1pt) node[above] {$O$};\n"
            "\\fill (A) circle (1pt) node[above left] {$A$};\n"
            "\\fill (B) circle (1pt) node[below right] {$B$};\n"
            "\\fill (C) circle (1pt) node[below left] {$C$};\n"
            "\\fill (D) circle (1pt) node[above right] {$D$};\n"
            "\\fill (M) circle (1pt) node[left] {$M$};\n"
            "\\fill (N) circle (1pt) node[right] {$N$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Trong một khuôn viên hình chữ nhật có hai lối đi thẳng cắt nhau tại $O$ là trung điểm của mỗi lối đi. Hai tòa nhà $A$ và $B$ nằm ở hai đầu của lối đi thứ nhất ($OA = OB = %s\\text{ m}$), hai tòa nhà $C$ và $D$ nằm ở hai đầu của lối đi thứ hai ($OC = OD = %s\\text{ m}$). Người ta lắp một trạm phát sóng Wi-Fi tại vị trí $O$. \\\\*
            a) Chứng minh rằng khoảng cách đường chim bay từ tòa nhà $A$ đến tòa nhà $C$ bằng khoảng cách đường chim bay từ tòa nhà $B$ đến tòa nhà $D$, và tính $BD$ biết $AC = %s\\text{ m}$. \\\\*
            b) Nếu người ta kéo một đường dây cáp mạng thẳng đi qua trạm $O$, nối từ một điểm $M$ trên tường nối $AC$ đến một điểm $N$ trên tường nối $BD$ sao cho $OM = %s\\text{ m}$. Chứng minh rằng trạm $O$ cũng là trung điểm của đoạn dây cáp $MN$ và tính tổng chiều dài dây cáp $MN$.
            %s'''
            % (len_OA, len_OC, len_AC, len_OM, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Xét $\\Delta OAC$ và $\\Delta OBD$ có:\\\\*
            $OA = OB = %s\\text{ m}$ (theo giả thiết);\\\\*
            $\\widehat{AOC} = \\widehat{BOD}$ (hai góc đối đỉnh);\\\\*
            $OC = OD = %s\\text{ m}$ (theo giả thiết).\\\\*
            Vậy $\\Delta OAC = \\Delta OBD$ (c.g.c).\\\\*
            Suy ra $BD = AC = %s\\text{ m}$ (hai cạnh tương ứng). Vậy khoảng cách đường chim bay từ $A$ đến $C$ bằng khoảng cách từ $B$ đến $D$.
            \\item Từ $\\Delta OAC = \\Delta OBD$ suy ra $\\widehat{OAC} = \\widehat{OBD}$ (hai góc tương ứng).\\\\*
            Xét $\\Delta OAM$ và $\\Delta OBN$ có:\\\\*
            $\\widehat{OAM} = \\widehat{OBN}$ (chứng minh trên);\\\\*
            $OA = OB = %s\\text{ m}$ (theo giả thiết);\\\\*
            $\\widehat{AOM} = \\widehat{BON}$ (hai góc đối đỉnh vì $M, O, N$ thẳng hàng).\\\\*
            Vậy $\\Delta OAM = \\Delta OBN$ (g.c.g).\\\\*
            Suy ra $ON = OM = %s\\text{ m}$ (hai cạnh tương ứng). Mà $O$ nằm giữa $M$ và $N$ nên trạm $O$ chính là trung điểm của đoạn dây cáp $MN$.\\\\*
            Tổng chiều dài đoạn dây cáp là $MN = OM + ON = %s + %s = %s\\text{ m}$.
            \\end{enumEX}'''
            % (len_OA, len_OC, len_AC, len_OA, len_OM, len_OM, len_OM, 2 * len_OM)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\loigiai{\n' +
        str(loigiai) + '\n}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
